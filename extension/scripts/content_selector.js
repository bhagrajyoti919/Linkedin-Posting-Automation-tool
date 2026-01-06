class ContentSelector {
    constructor() {
        this.excitingKeywords = [
            'breakthrough', 'revolutionary', 'game-changing', 'major', 'significant',
            'announcement', 'launch', 'release', 'update', 'innovation', 'discovery',
            'partnership', 'acquisition', 'funding', 'investment', 'milestone',
            'gpt', 'openai', 'anthropic', 'google', 'microsoft', 'meta', 'apple',
            'ai', 'artificial intelligence', 'machine learning', 'deep learning',
            'startup', 'unicorn', 'billion', 'million'
        ];
    }

    selectBestPost(posts) {
        if (!posts || posts.length === 0) return null;

        // Calculate scores
        const scoredPosts = posts.map(post => {
            const engagementScore = post.data.score + (post.data.num_comments * 2);
            let finalScore = engagementScore;

            // Keyword bonus
            const titleLower = post.data.title.toLowerCase();
            this.excitingKeywords.forEach(keyword => {
                if (titleLower.includes(keyword)) {
                    finalScore += 100;
                }
            });

            // Recency bonus (< 12 hours)
            const hoursOld = (Date.now() / 1000 - post.data.created_utc) / 3600;
            if (hoursOld < 12) {
                finalScore += 50;
            }

            return { ...post.data, finalScore };
        });

        // Sort by score
        scoredPosts.sort((a, b) => b.finalScore - a.finalScore);

        return scoredPosts[0];
    }

    generateLinkedInContent(post) {
        return `🤖 AI News Update: ${post.title}

This caught my attention today! The AI space is moving at lightning speed, and this development could have significant implications for the industry.

What are your thoughts on this? How do you think it will impact the AI landscape?

#AI #ArtificialIntelligence #TechNews #Innovation #MachineLearning #Technology #FutureOfWork

Read more: ${post.url}`;
    }
}
