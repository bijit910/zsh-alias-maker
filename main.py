#!/usr/bin/env python3
import re
import shlex
from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gio, Gtk


class AliasMaker(Adw.Application):
    def __init__(self):
        super().__init__(application_id="io.github.orio.ZshAliasMaker", flags=Gio.ApplicationFlags.DEFAULT_FLAGS)

    def do_activate(self):
        window = self.props.active_window
        if window is None:
            window = Adw.ApplicationWindow(application=self, title="Zsh Alias Maker")
            window.set_default_size(520, 360)
            window.set_size_request(360, 300)

            toolbar = Adw.ToolbarView()
            header = Adw.HeaderBar()
            toolbar.add_top_bar(header)

            content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
            content.set_margin_top(28)
            content.set_margin_bottom(24)
            content.set_margin_start(24)
            content.set_margin_end(24)

            intro = Gtk.Label(label="Create a shell shortcut")
            intro.add_css_class("title-2")
            intro.set_xalign(0)
            content.append(intro)

            description = Gtk.Label(label="Add an alias to the end of your .zshrc file.")
            description.add_css_class("dim-label")
            description.set_xalign(0)
            content.append(description)

            name_label = Gtk.Label(label="Alias name")
            name_label.set_xalign(0)
            content.append(name_label)
            self.name_entry = Gtk.Entry(placeholder_text="e.g. gs")
            self.name_entry.set_input_purpose(Gtk.InputPurpose.FREE_FORM)
            content.append(self.name_entry)

            command_label = Gtk.Label(label="Command")
            command_label.set_xalign(0)
            content.append(command_label)
            self.command_entry = Gtk.Entry(placeholder_text="e.g. git status")
            self.command_entry.set_input_purpose(Gtk.InputPurpose.FREE_FORM)
            content.append(self.command_entry)

            self.message = Gtk.Label()
            self.message.set_xalign(0)
            self.message.set_wrap(True)
            content.append(self.message)

            self.add_button = Gtk.Button(label="Add")
            self.add_button.add_css_class("suggested-action")
            self.add_button.set_halign(Gtk.Align.END)
            self.add_button.connect("clicked", self.on_add)
            content.append(self.add_button)
            window.set_default_widget(self.add_button)

            toolbar.set_content(content)
            window.set_content(toolbar)
        window.present()
        self.name_entry.grab_focus()

    def on_add(self, _button):
        name = self.name_entry.get_text().strip()
        command = self.command_entry.get_text().strip()
        if not name or not command:
            self.show_message("Enter both an alias name and a command.", error=True)
            return
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", name):
            self.show_message("Use letters, numbers, underscores, or hyphens; the name must start with a letter or underscore.", error=True)
            return

        zshrc = Path.home() / ".zshrc"
        line = f"alias {name}={shlex.quote(command)}\n"
        try:
            with zshrc.open("a", encoding="utf-8") as config:
                if zshrc.stat().st_size and not zshrc.read_bytes().endswith(b"\n"):
                    config.write("\n")
                config.write(line)
        except OSError as error:
            self.show_message(f"Could not update {zshrc}: {error}", error=True)
            return

        self.name_entry.set_text("")
        self.command_entry.set_text("")
        self.show_message(f"Added alias “{name}” to ~/.zshrc.")
        self.name_entry.grab_focus()

    def show_message(self, text, error=False):
        self.message.set_text(text)
        self.message.remove_css_class("success")
        self.message.remove_css_class("error")
        self.message.add_css_class("error" if error else "success")


if __name__ == "__main__":
    app = AliasMaker()
    raise SystemExit(app.run())
