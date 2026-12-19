# Zsh Alias Maker

A small GNOME GTK 4 and libadwaita app for appending aliases to `~/.zshrc`.

## Requirements

- Python 3
- GTK 4 and libadwaita introspection bindings (`python-gobject`, `gtk4`, and `libadwaita` packages on your distribution)

## Run

```sh
python3 main.py
```

Enter an alias name and command, then choose **Add**. The command is shell-quoted in the generated alias; after a successful write, both fields are cleared for the next alias. Open a new terminal or run `source ~/.zshrc` to use aliases you added.

## Add it to the GNOME app launcher

Copy the desktop entry into your local applications directory:

```sh
mkdir -p ~/.local/share/applications
cp io.github.orio.ZshAliasMaker.desktop ~/.local/share/applications/
mkdir -p ~/.local/share/icons/hicolor/scalable/apps
cp icons/hicolor/scalable/apps/io.github.orio.ZshAliasMaker.svg ~/.local/share/icons/hicolor/scalable/apps/
```

GNOME should then find **Zsh Alias Maker** in Activities search. The launcher currently points to this project at `/home/orio/GnomeProjects/zsh-alias-maker/main.py`, so keep the project there or edit the `Exec` line in the desktop file to match its location. You can right-click the running app in the dock and choose **Pin to Dash** to keep it there.
