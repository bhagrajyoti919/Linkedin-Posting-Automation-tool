document.addEventListener('DOMContentLoaded', () => {
    const fetchBtn = document.getElementById('fetch-btn');
    const postBtn = document.getElementById('post-btn');
    const statusDiv = document.getElementById('status');
    const previewArea = document.getElementById('preview-area');
    const sourceTitle = document.getElementById('source-title');
    const postContent = document.getElementById('post-content');
    
    const selector = new ContentSelector();

    fetchBtn.addEventListener('click', async () => {
        try {
            updateStatus('Fetching from Reddit...', 'blue');
            fetchBtn.disabled = true;

            const response = await fetch('https://www.reddit.com/r/artificial/top.json?limit=20&t=day');
            if (!response.ok) throw new Error('Failed to fetch Reddit data');
            
            const data = await response.json();
            const posts = data.data.children;
            
            const bestPost = selector.selectBestPost(posts);
            
            if (bestPost) {
                const content = selector.generateLinkedInContent(bestPost);
                
                // Show preview
                sourceTitle.textContent = bestPost.title;
                postContent.value = content;
                previewArea.style.display = 'block';
                fetchBtn.style.display = 'none';
                
                updateStatus('Content generated! Review below.', 'green');
                
                // Save to storage
                chrome.storage.local.set({ pendingPost: content });
            } else {
                throw new Error('No suitable posts found');
            }

        } catch (error) {
            updateStatus(`Error: ${error.message}`, 'red');
            fetchBtn.disabled = false;
        }
    });

    postBtn.addEventListener('click', async () => {
        const content = postContent.value;
        if (!content) return;

        updateStatus('Opening LinkedIn...', 'blue');
        
        await chrome.storage.local.set({ 
            pendingPost: content,
            autoPost: true,
            autoPostDelayMs: 25000
        });

        chrome.tabs.create({ url: 'https://www.linkedin.com/feed/' });
    });

    function updateStatus(text, color = 'black') {
        statusDiv.textContent = text;
        statusDiv.style.color = color;
    }
});
