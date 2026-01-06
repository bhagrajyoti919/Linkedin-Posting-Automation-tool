document.addEventListener('DOMContentLoaded', () => {
    const fetchBtn = document.getElementById('fetch-btn');
    const postBtn = document.getElementById('post-btn');
    const refreshBtn = document.getElementById('refresh-btn');
    const statusDiv = document.getElementById('status');
    const previewArea = document.getElementById('preview-area');
    const sourceTitle = document.getElementById('source-title');
    const postContent = document.getElementById('post-content');
    
    const selector = new ContentSelector();
    let currentPosts = [];
    let currentIndex = 0;

    fetchBtn.addEventListener('click', async () => {
        try {
            updateStatus('Fetching from Reddit...', 'blue');
            fetchBtn.disabled = true;

            const response = await fetch('https://www.reddit.com/r/artificial/top.json?limit=25&t=day');
            if (!response.ok) throw new Error('Failed to fetch Reddit data');
            
            const data = await response.json();
            const posts = data.data.children;
            
            // Get all scored posts instead of just the best one
            currentPosts = selector.selectBestPost(posts);
            currentIndex = 0;
            
            if (currentPosts && currentPosts.length > 0) {
                displayPost(currentPosts[0]);
                
                previewArea.style.display = 'block';
                fetchBtn.style.display = 'none';
                
                updateStatus('Content generated! Review below.', 'green');
            } else {
                throw new Error('No suitable posts found');
            }

        } catch (error) {
            updateStatus(`Error: ${error.message}`, 'red');
            fetchBtn.disabled = false;
        }
    });

    refreshBtn.addEventListener('click', () => {
        if (!currentPosts || currentPosts.length === 0) return;

        // Increment index and cycle back to 0 if at end
        currentIndex = (currentIndex + 1) % currentPosts.length;
        
        const nextPost = currentPosts[currentIndex];
        displayPost(nextPost);
        
        updateStatus(`Showing post ${currentIndex + 1} of ${currentPosts.length}`, 'blue');
    });

    function displayPost(post) {
        const content = selector.generateLinkedInContent(post);
        
        // Update UI
        sourceTitle.textContent = post.title;
        postContent.value = content;
        
        // Save to storage immediately so it's ready for posting
        chrome.storage.local.set({ pendingPost: content });
    }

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
