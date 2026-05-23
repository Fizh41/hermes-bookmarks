#!/usr/bin/env python3
"""hermes-bookmarks - Lightweight CLI bookmark manager for developers."""

import sys
import os
import json
import subprocess
from datetime import datetime
from pathlib import Path

BOOKMARKS_DIR = Path.home() / ".hermes-bookmarks"
BOOKMARKS_FILE = BOOKMARKS_DIR / "bookmarks.json"

def init():
    """Initialize bookmarks directory."""
    BOOKMARKS_DIR.mkdir(parents=True, exist_ok=True)
    if not BOOKMARKS_FILE.exists():
        with open(BOOKMARKS_FILE, "w") as f:
            json.dump({"bookmarks": [], "tags": []}, f, indent=2)

def load_bookmarks() -> dict:
    """Load bookmarks from file."""
    init()
    with open(BOOKMARKS_FILE, "r") as f:
        return json.load(f)

def save_bookmarks(data: dict):
    """Save bookmarks to file."""
    BOOKMARKS_DIR.mkdir(parents=True, exist_ok=True)
    with open(BOOKMARKS_FILE, "w") as f:
        json.dump(data, f, indent=2)

def add_bookmark(url: str, title: str, tags: list = None):
    """Add a new bookmark."""
    data = load_bookmarks()
    
    bookmark = {
        "id": len(data["bookmarks"]) + 1,
        "url": url,
        "title": title,
        "tags": tags or [],
        "created": datetime.now().isoformat(),
        "accessed": 0
    }
    
    data["bookmarks"].append(bookmark)
    
    # Auto-add tags
    if tags:
        for tag in tags:
            if tag not in data["tags"]:
                data["tags"].append(tag)
    
    save_bookmarks(data)
    print(f"✅ Bookmark added: {title}")
    print(f"   URL: {url}")
    if tags:
        print(f"   Tags: {', '.join(tags)}")

def list_bookmarks(tag: str = None):
    """List bookmarks, optionally filtered by tag."""
    data = load_bookmarks()
    bookmarks = data["bookmarks"]
    
    if tag:
        bookmarks = [b for b in bookmarks if tag in b["tags"]]
        print(f"📚 Bookmarks tagged '{tag}':\n")
    else:
        print(f"📚 All bookmarks ({len(bookmarks)}):\n")
    
    if not bookmarks:
        print("No bookmarks found.")
        return
    
    for bm in bookmarks:
        tags = ", ".join(bm["tags"]) if bm["tags"] else "no tags"
        print(f"  [{bm['id']}] {bm['title']}")
        print(f"      URL: {bm['url']}")
        print(f"      Tags: {tags}")
        print(f"      Added: {bm['created'][:10]}")
        print()

def show_bookmark(bookmark_id: int):
    """Show details of a specific bookmark."""
    data = load_bookmarks()
    
    for bm in data["bookmarks"]:
        if bm["id"] == bookmark_id:
            print(f"📚 Bookmark #{bm['id']}")
            print(f"   Title: {bm['title']}")
            print(f"   URL: {bm['url']}")
            print(f"   Tags: {', '.join(bm['tags']) if bm['tags'] else 'none'}")
            print(f"   Created: {bm['created'][:19]}")
            print(f"   Accessed: {bm['accessed']} times")
            return
    
    print(f"❌ Bookmark not found: #{bookmark_id}")

def open_bookmark(bookmark_id: int):
    """Open bookmark in default browser."""
    data = load_bookmarks()
    
    for bm in data["bookmarks"]:
        if bm["id"] == bookmark_id:
            print(f"🌐 Opening: {bm['title']}")
            print(f"   URL: {bm['url']}")
            
            # Increment access count
            bm["accessed"] += 1
            save_bookmarks(data)
            
            # Try to open in browser
            try:
                import webbrowser
                webbrowser.open(bm["url"])
                print("✅ Opened in browser")
            except Exception as e:
                print(f"⚠️  Could not open browser: {e}")
                print(f"   Manual URL: {bm['url']}")
            return
    
    print(f"❌ Bookmark not found: #{bookmark_id}")

def delete_bookmark(bookmark_id: int):
    """Delete a bookmark."""
    data = load_bookmarks()
    
    for i, bm in enumerate(data["bookmarks"]):
        if bm["id"] == bookmark_id:
            removed = data["bookmarks"].pop(i)
            
            # Re-index remaining bookmarks
            for j, b in enumerate(data["bookmarks"]):
                b["id"] = j + 1
            
            save_bookmarks(data)
            print(f"🗑️  Deleted: {removed['title']}")
            return
    
    print(f"❌ Bookmark not found: #{bookmark_id}")

def search_bookmarks(query: str):
    """Search bookmarks by title, URL, or tags."""
    data = load_bookmarks()
    results = []
    
    for bm in data["bookmarks"]:
        if (query.lower() in bm["title"].lower() or 
            query.lower() in bm["url"].lower() or 
            any(query.lower() in tag.lower() for tag in bm["tags"])):
            results.append(bm)
    
    if results:
        print(f"🔍 Found {len(results)} matches:\n")
        for bm in results:
            tags = ", ".join(bm["tags"]) if bm["tags"] else "no tags"
            print(f"  [{bm['id']}] {bm['title']}")
            print(f"      {bm['url']}")
            print(f"      Tags: {tags}\n")
    else:
        print(f"🔍 No matches for: {query}")

def list_tags():
    """List all unique tags."""
    data = load_bookmarks()
    
    if not data["tags"]:
        print("📝 No tags found.")
        return
    
    print(f"🏷️  Tags ({len(data['tags'])}):\n")
    for tag in sorted(data["tags"]):
        count = sum(1 for b in data["bookmarks"] if tag in b["tags"])
        print(f"  • {tag} ({count} bookmarks)")

def export_bookmarks(format: str = "json"):
    """Export bookmarks to file."""
    data = load_bookmarks()
    
    if format == "json":
        export_file = "bookmarks_export.json"
        with open(export_file, "w") as f:
            json.dump(data, f, indent=2)
    elif format == "html":
        export_file = "bookmarks_export.html"
        html = """<!DOCTYPE html>
<html>
<head>
    <title>Bookmarks Export</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        h1 { color: #333; }
        .bookmark { margin: 20px 0; padding: 15px; background: #f5f5f5; border-radius: 5px; }
        .bookmark h3 { margin: 0 0 10px 0; }
        .bookmark a { color: #0066cc; }
        .tags { color: #666; font-size: 0.9em; }
    </style>
</head>
<body>
    <h1>📚 Bookmarks Export</h1>
"""
        for bm in data["bookmarks"]:
            tags = ", ".join(bm["tags"]) if bm["tags"] else "no tags"
            html += f"""
    <div class="bookmark">
        <h3>{bm['title']}</h3>
        <p><a href="{bm['url']}" target="_blank">{bm['url']}</a></p>
        <p class="tags">Tags: {tags}</p>
    </div>
"""
        html += """
</body>
</html>"""
        with open(export_file, "w") as f:
            f.write(html)
    else:
        print(f"❌ Unsupported format: {format}")
        return
    
    print(f"✅ Exported to: {export_file}")
    print(f"   Bookmarks: {len(data['bookmarks'])}")

def stats():
    """Show bookmark statistics."""
    data = load_bookmarks()
    bookmarks = data["bookmarks"]
    
    print(f"📊 Bookmark Statistics\n")
    print(f"  Total bookmarks: {len(bookmarks)}")
    print(f"  Total tags: {len(data['tags'])}")
    
    if bookmarks:
        total_accessed = sum(bm["accessed"] for bm in bookmarks)
        print(f"  Total accesses: {total_accessed}")
        
        most_accessed = max(bookmarks, key=lambda x: x["accessed"])
        print(f"  Most accessed: {most_accessed['title']} ({most_accessed['accessed']} times)")
        
        # Count by domain
        domains = {}
        for bm in bookmarks:
            try:
                domain = bm['url'].split('/')[2]
                domains[domain] = domains.get(domain, 0) + 1
            except:
                pass
        
        if domains:
            print(f"\n  Top domains:")
            for domain, count in sorted(domains.items(), key=lambda x: x[1], reverse=True)[:5]:
                print(f"    • {domain}: {count}")

def main():
    if len(sys.argv) < 2:
        print("hermes-bookmarks - Lightweight CLI bookmark manager")
        print("\nUsage:")
        print("  bookmarks add <url> <title> [tag1,tag2]   Add a bookmark")
        print("  bookmarks list [tag]                       List bookmarks")
        print("  bookmarks show <id>                        Show bookmark details")
        print("  bookmarks open <id>                        Open in browser")
        print("  bookmarks delete <id>                      Delete a bookmark")
        print("  bookmarks search <query>                   Search bookmarks")
        print("  bookmarks tags                             List all tags")
        print("  bookmarks export [json|html]               Export bookmarks")
        print("  bookmarks stats                            Show statistics")
        return
    
    cmd = sys.argv[1]
    
    if cmd == "add":
        if len(sys.argv) < 4:
            print("Usage: bookmarks add <url> <title> [tag1,tag2]")
            return
        url = sys.argv[2]
        title = sys.argv[3]
        tags = sys.argv[4].split(",") if len(sys.argv) > 4 else []
        add_bookmark(url, title, tags)
    
    elif cmd == "list":
        tag = sys.argv[2] if len(sys.argv) > 2 else None
        list_bookmarks(tag)
    
    elif cmd == "show":
        if len(sys.argv) < 3:
            print("Usage: bookmarks show <id>")
            return
        show_bookmark(int(sys.argv[2]))
    
    elif cmd == "open":
        if len(sys.argv) < 3:
            print("Usage: bookmarks open <id>")
            return
        open_bookmark(int(sys.argv[2]))
    
    elif cmd == "delete":
        if len(sys.argv) < 3:
            print("Usage: bookmarks delete <id>")
            return
        delete_bookmark(int(sys.argv[2]))
    
    elif cmd == "search":
        if len(sys.argv) < 3:
            print("Usage: bookmarks search <query>")
            return
        search_bookmarks(sys.argv[2])
    
    elif cmd == "tags":
        list_tags()
    
    elif cmd == "export":
        fmt = sys.argv[2] if len(sys.argv) > 2 else "json"
        export_bookmarks(fmt)
    
    elif cmd == "stats":
        stats()
    
    else:
        print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    main()
