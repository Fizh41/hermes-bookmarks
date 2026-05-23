# hermes-bookmarks

A lightweight Python CLI bookmark manager built for developers who live in the terminal. Save, organize, search, and open your favorite URLs without leaving the command line. Zero dependencies, tag-based organization, and export to JSON or HTML.

## Why hermes-bookmarks?

- **Zero Dependencies** — Pure Python 3, no external packages needed
- **Tag-Based Organization** — Categorize bookmarks with custom tags
- **Instant Search** — Find bookmarks by title, URL, or tags
- **Open in Browser** — Launch bookmarks directly from terminal
- **Export Options** — Export to JSON or styled HTML
- **Statistics** — Track access counts and top domains
- **Lightweight** — Under 300 lines of code, instant startup

## Features

- ✅ **Add bookmarks** with URL, title, and tags
- ✅ **List bookmarks** with optional tag filter
- ✅ **Show details** including access count
- ✅ **Open in browser** with access tracking
- ✅ **Delete bookmarks** by ID
- ✅ **Search** by title, URL, or tags
- ✅ **Tag management** — list all tags with counts
- ✅ **Export** to JSON or styled HTML
- ✅ **Statistics** — top domains, most accessed, totals
- ✅ **Auto-save** to `~/.hermes-bookmarks/bookmarks.json`

## Installation

### Option 1: Clone & Link (Recommended)
```bash
git clone https://github.com/Fizh41/hermes-bookmarks.git
cd hermes-bookmarks
chmod +x bookmarks.py
sudo ln -s $(pwd)/bookmarks.py /usr/local/bin/bookmarks
```

### Option 2: Copy to PATH
```bash
git clone https://github.com/Fizh41/hermes-bookmarks.git
sudo cp hermes-bookmarks/bookmarks.py /usr/local/bin/bookmarks
sudo chmod +x /usr/local/bin/bookmarks
```

## Usage

### Add a bookmark
```bash
bookmarks add "https://github.com" "GitHub" "dev,git,code"
```

Output:
```
✅ Bookmark added: GitHub
   URL: https://github.com
   Tags: dev, git, code
```

### List all bookmarks
```bash
bookmarks list
```

Output:
```
📚 All bookmarks (3):

  [1] GitHub
      URL: https://github.com
      Tags: dev, git, code
      Added: 2026-05-23

  [2] Stack Overflow
      URL: https://stackoverflow.com
      Tags: dev, qa
      Added: 2026-05-23

  [3] Hacker News
      URL: https://news.ycombinator.com
      Tags: news, tech
      Added: 2026-05-23
```

### Filter by tag
```bash
bookmarks list dev
```

### Show bookmark details
```bash
bookmarks show 1
```

Output:
```
📚 Bookmark #1
   Title: GitHub
   URL: https://github.com
   Tags: dev, git, code
   Created: 2026-05-23 12:00:00
   Accessed: 5 times
```

### Open in browser
```bash
bookmarks open 1
```

### Search bookmarks
```bash
bookmarks search "python"
```

### List all tags
```bash
bookmarks tags
```

Output:
```
🏷️  Tags (5):

  • code (2 bookmarks)
  • dev (3 bookmarks)
  • git (1 bookmarks)
  • news (1 bookmarks)
  • tech (2 bookmarks)
```

### Export bookmarks
```bash
bookmarks export json    # Export to bookmarks_export.json
bookmarks export html    # Export to styled HTML file
```

### View statistics
```bash
bookmarks stats
```

Output:
```
📊 Bookmark Statistics

  Total bookmarks: 15
  Total tags: 8
  Total accesses: 42
  Most accessed: GitHub (12 times)

  Top domains:
    • github.com: 5
    • stackoverflow.com: 3
    • docs.python.org: 2
```

### Delete a bookmark
```bash
bookmarks delete 2
```

## Storage

Bookmarks are stored in `~/.hermes-bookmarks/bookmarks.json`:

```json
{
  "bookmarks": [
    {
      "id": 1,
      "url": "https://github.com",
      "title": "GitHub",
      "tags": ["dev", "git", "code"],
      "created": "2026-05-23T12:00:00",
      "accessed": 5
    }
  ],
  "tags": ["dev", "git", "code"]
}
```

## Use Cases

### For Developers
- Save documentation links with tags
- Quick access to frequently used tools
- Organize project-related URLs

### For Researchers
- Collect reference materials by topic
- Track which sources you visit most
- Export bibliography as HTML

### For Sysadmins
- Store server dashboards and monitoring URLs
- Organize cloud console links
- Quick access to documentation

## Requirements

- Python 3.7 or higher
- No external dependencies

## Project Stats

- **Lines of Code:** ~280 (main script)
- **Dependencies:** 0 (zero external packages)
- **File Size:** ~10 KB
- **License:** MIT

## Roadmap

- [ ] Import from browser bookmarks (Chrome, Firefox)
- [ ] Fuzzy search
- [ ] Bookmark groups/folders
- [ ] URL health check (detect dead links)
- [ ] Sync via Git

## Contributing

Feel free to fork, modify, and submit PRs. Keep it simple and lightweight.

## License

MIT License — See LICENSE file for details

## Author

Created by [Fizh41](https://github.com/Fizh41)

---

**Made with ❤️ for terminal enthusiasts**
