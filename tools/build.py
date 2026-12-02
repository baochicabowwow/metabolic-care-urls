#!/usr/bin/env python3
"""Build the Krestrel website from the text files in content/.

    python3 tools/build.py

Reads:   content/pages/*.md (homepage, Features, Works with AI, blog index)
         content/blog/*.md  (one file per post; files starting with _ are skipped)
Writes:  index.html, features/, ai/, blog/ (index and every post), and updates the post
         list in sitemap.xml and the Blog list in llms.txt.

Never touches the hand-written pages: privacy/, terms/, support/, oauth/, invite/.
Needs only the Python that comes with macOS (3.9 or newer); nothing to install.
See content/README.md for how to write and edit content.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from kbuild import blog, common, pages  # noqa: E402
from kbuild.frontmatter import ContentError  # noqa: E402


def main():
    if sys.version_info < (3, 9):
        print('This needs Python 3.9 or newer (you have %d.%d).' % sys.version_info[:2])
        return 1
    try:
        blog_meta = pages.build()
        posts = blog.build(blog_meta)
    except ContentError as e:
        print('\nCould not build the site. Fix this and run it again:\n\n  %s\n' % e)
        return 1
    drafts = [p['slug'] for p in posts if p['draft']]
    print('Built %d pages and %d blog posts%s.' % (3, len(posts) - len(drafts), (' (+%d draft)' % len(drafts)) if drafts else ''))
    if common.WRITTEN:
        print('Changed files:')
        for rel in common.WRITTEN:
            print('  ' + rel)
    else:
        print('Nothing changed.')
    print('Preview: python3 -m http.server 8000, then open http://localhost:8000')
    return 0


if __name__ == '__main__':
    sys.exit(main())
