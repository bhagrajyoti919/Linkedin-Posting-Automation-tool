// Core Logic: Execute automation regardless of load state
const init = () => {
    // Check if we have already run to avoid double execution
    if (window.hasLinkedInAutomationRun) return;
    window.hasLinkedInAutomationRun = true;

    chrome.storage.local.get(['pendingPost', 'autoPost'], (data) => {
        if (data.autoPost && data.pendingPost) {
            console.log('🤖 AI News Poster: Automation triggered. Looking for "Start a post"...');
            
            // Clear flag immediately to prevent loop on reload
            chrome.storage.local.remove('autoPost');
            
            // Start attempting to post immediately - the poller handles the waiting
            attemptPost(data.pendingPost);
        }
    });
};

// Check readyState to decide when to run
if (document.readyState === 'complete' || document.readyState === 'interactive') {
    // Page already loaded, run immediately
    init();
} else {
    // Page loading, wait for event
    window.addEventListener('load', init);
}

async function attemptPost(content) {
    // Robust selectors for the "Start a post" trigger
    const startPostSelectors = [
        // Standard button class
        "button.share-box-feed-entry__trigger",
        // Aria label match
        "button[aria-label*='Start a post']",
        // Generic container match (often used in mobile/responsive views)
        "div.share-box-feed-entry__trigger",
        // Text-based fallback (XPath) - Most robust for changing classes
        "xpath://span[contains(text(), 'Start a post')]/ancestor::button",
        "xpath://span[contains(text(), 'Start a post')]/ancestor::div[@role='button']",
        // Direct text match if it's just a div
        "xpath://*[text()='Start a post']"
    ];

    try {
        console.log('🤖 Polling for "Start a post" button...');
        // Wait up to 30 seconds for the button to appear
        const startBtn = await waitForElement(startPostSelectors, 30000);
        
        console.log('🤖 Found trigger, clicking...');
        startBtn.click();
        
        // Wait for the modal editor
        console.log('🤖 Waiting for editor...');
        const editorSelectors = [
            "div.ql-editor",
            "div[contenteditable='true'][role='textbox']",
            "div[data-placeholder*='What do you want to talk about']",
            "div[aria-label*='Text editor']",
            ".share-creation-state__text-editor .ql-editor"
        ];
        
        const editor = await waitForElement(editorSelectors, 30000);
        
        console.log('🤖 Found editor, inserting content...');
        
        // Ensure editor is focused
        editor.focus();
        
        // Strategy 1: execCommand (Best for rich text editors)
        const success = document.execCommand('insertText', false, content);
        
        // Strategy 2: Direct manipulation + Event dispatch (Fallback)
        if (!success || editor.textContent.trim().length === 0) {
            console.log('🤖 execCommand failed/empty, trying direct insertion...');
            editor.innerText = content;
            editor.dispatchEvent(new Event('input', { bubbles: true }));
            editor.dispatchEvent(new Event('change', { bubbles: true }));
        }

        console.log('🤖 Content inserted! Ready for review.');
        
    } catch (error) {
        console.error('🤖 Automation error:', error.message);
    }
}

function waitForElement(selectors, timeout = 30000) {
    return new Promise((resolve, reject) => {
        const startTime = Date.now();
        
        const check = () => {
            for (const selector of selectors) {
                let el;
                if (selector.startsWith('xpath:')) {
                    const xpath = selector.replace('xpath:', '');
                    try {
                        const result = document.evaluate(xpath, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null);
                        el = result.singleNodeValue;
                    } catch (e) {
                        // Ignore invalid XPath errors
                    }
                } else {
                    el = document.querySelector(selector);
                }
                
                // Element must exist and be visible (offsetParent check)
                if (el && el.offsetParent !== null) {
                    resolve(el);
                    return;
                }
            }
            
            if (Date.now() - startTime > timeout) {
                reject(new Error(`Element not found within ${timeout}ms`));
                return;
            }
            
            // Poll every 100ms
            requestAnimationFrame(check);
        };
        
        check();
    });
}
