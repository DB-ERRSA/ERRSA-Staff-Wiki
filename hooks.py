import base64
import html
import json
import os
from html.parser import HTMLParser
from pathlib import Path

from mkdocs.structure.files import File
from mkdocs.utils import get_relative_url

RELEASE_FILE = "docs/changelog/releases.md"


def on_config(config):
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if repository and "/" in repository:
        config["repo_url"] = "https://github.com/" + repository
        config["repo_name"] = repository
        config["edit_uri"] = "edit/main/docs/"
        owner, name = repository.split("/", 1)
        config["site_url"] = f"https://{owner}.github.io/{name}/"
    else:
        config["site_url"] = "http://127.0.0.1:8000/"
    config["site_url"] = os.environ.get("WIKI_SITE_URL", config["site_url"])
    config.extra["wiki_repository"] = repository
    return config


def on_files(files, config):
    # A mapping is optional. Serve an empty default without changing any saved snapshot.
    mapping = "assets/wiki-sync/command-permission-map.json"
    if files.get_file_from_path(mapping) is None:
        files.append(File.generated(config, mapping, content='{"plugins":{}}'))
    return files


class PluginStatus(HTMLParser):
    """Use the guide's Wiki Sync key even when its display name differs."""

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "div" and "errsa-plugin-status" in fields.get("class", "").split():
            self.server = fields["data-server"]
            self.plugin = fields["data-plugin"]


def plugin_pages(markdown, page, config):
    """Build the directory and inventory links from the same navigation tree."""
    previews = json.loads((Path(config.docs_dir) / "assets/plugin-previews.json").read_text(encoding="utf-8"))
    sections = {item.title: item for item in page.parent.children if item.is_section}
    guides = {}
    for label, server in (("Proxy Server", "velocity"), ("Primary Server", "survival")):
        section = sections[label]
        groups = [section] if server == "velocity" else section.children
        output = []
        for group in groups:
            if group is not section:
                output.append(f"### {group.title}")
            cards = []
            for guide in group.children:
                status = PluginStatus()
                status.feed(guide.file.content_string)
                if getattr(status, "server", None) != server:
                    raise ValueError(f"{guide.file.src_uri} needs a {server} status block")
                href = get_relative_url(guide.url, page.url)
                identity = server + "/" + status.plugin.lower()
                if identity in guides:
                    raise ValueError(f"Duplicate plugin guide for {identity}")
                guides[identity] = href
                if page.file.src_uri == "plugins/live-inventory.md":
                    continue
                slug = Path(guide.file.src_uri).stem
                key = "proxy/" + slug if server == "velocity" else slug
                info = previews.get(key, {})
                detail = html.escape(info.get("summary", "Open the plugin guide for details."))
                name = html.escape(guide.title)
                tip = f"tip-{server}-{slug}"
                links = [f'<a href="{href}">Open guide →</a>']
                for field, text in (("external", "Documentation"), ("download", "Download")):
                    if info.get(field):
                        url = html.escape(info[field])
                        links.append(f'<a href="{url}" target="_blank" rel="noopener">{text} ↗</a>')
                cards.append(
                    f'<div class="plugin-item" data-server="{server}" data-plugin="{html.escape(status.plugin)}">'
                    f'<a class="plugin-name" href="{href}" aria-describedby="{tip}">{name}</a>'
                    '<div class="plugin-version" aria-live="polite"></div>'
                    f'<div class="plugin-tip" id="{tip}" role="note"><strong>{name} · {label}</strong>'
                    f'<p>{detail}</p><div class="plugin-tip-links">{"".join(links)}</div></div></div>'
                )
            output.append('<div class="plugin-grid">' + "\n".join(cards) + '</div>')
        markdown = markdown.replace(f"<!-- {server}-plugins -->", "\n\n".join(output))
    return markdown.replace("<!-- plugin-guides -->",
                            f'<div id="errsa-wiki-sync" data-guides="{html.escape(json.dumps(guides))}"></div>')


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri in {"plugins/index.md", "plugins/live-inventory.md"}:
        return plugin_pages(markdown, page, config)
    if page.file.src_uri != "changelog/releases.md":
        return markdown
    repository = config.extra.get("wiki_repository", "")
    encoded = base64.b64encode(
        Path(page.file.abs_src_path).read_bytes()
        ).decode("ascii")
    widget = (
        '<div class="wiki-editor" id="wiki-editor" '
        f'data-repo="{html.escape(repository, quote=True)}" '
        f'data-source="{encoded}" '
        f'data-path="{RELEASE_FILE}">'
        '<button type="button" class="md-button md-button--primary" id="wiki-edit-open">Edit changelog here</button>'
        '<div id="wiki-edit-panel" hidden>'
        '<p class="wiki-edit-hint">Edit the Markdown below. Saving commits to the wiki repository and publishes through GitHub Pages.</p>'
        '<label for="wiki-edit-text">Changelog Markdown</label>'
        '<textarea id="wiki-edit-text" spellcheck="false"></textarea>'
        '<div class="wiki-edit-controls">'
        '<label for="wiki-edit-token">GitHub fine-grained token with Contents read and write access to this repository</label>'
        '<input id="wiki-edit-token" type="password" autocomplete="off" placeholder="Paste token for this session">'
        '<button type="button" class="md-button md-button--primary" id="wiki-edit-save">Save and publish</button>'
        '<button type="button" class="md-button" id="wiki-edit-download">Download Markdown</button>'
        '<button type="button" class="md-button" id="wiki-edit-cancel">Close</button>'
        '</div><p role="status" aria-live="polite" id="wiki-edit-status"></p>'
        '</div></div>'
    )
    return markdown.replace("<!-- WIKI_EDITOR -->", widget, 1)
