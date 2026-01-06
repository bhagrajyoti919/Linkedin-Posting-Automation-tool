# LinkedIn AI News Poster - Chrome Extension

This extension replaces the Python automation script with a browser-based tool.

## 📦 Installation

1. Open Chrome and navigate to `chrome://extensions`.
2. Enable **Developer mode** (toggle in the top right).
3. Click **Load unpacked**.
4. Select the `extension` folder in this project (`d:\linkedin_news_automation\extension`).

**Note**: If you make changes to the code, go back to `chrome://extensions` and click the **Reload** icon (circular arrow) on the card for this extension.

## 🚀 Usage

1. Click the **AI Poster** icon in your browser toolbar.
2. Click **Fetch Top AI News**.
   - The extension will fetch the top posts from r/artificial for the day.
   - It will select the best one using the smart scoring algorithm.
   - It will generate a draft LinkedIn post.
3. Review and edit the content in the popup if needed.
4. Click **Post to LinkedIn**.
   - A new tab will open with LinkedIn.
   - The extension will automatically click "Start a post" and paste your content.
5. You just need to review and click **Post**!

## 🔧 Features

- **No API Keys Needed**: Fetches public Reddit data directly.
- **Secure**: Runs locally in your browser.
- **Smart Selection**: Uses the same engagement + keyword scoring logic as the Python script.
- **Manual Review**: You get to see the post before it goes live.
