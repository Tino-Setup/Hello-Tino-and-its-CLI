# Hello Tino & Hello Tino CLI

Welcome to the **Hello Tino** example repository! This project serves as an introductory example for the [Tino Setup suite](https://www.github.com/Tino-Setup), designed to help you "learn the ropes" and understand how to package and distribute your applications using Tino Setup.

## What is this?

This repository contains two very simple, complete applications built in Python:
1. **Hello Tino (GUI)**: A basic desktop graphical application created with Tkinter.
2. **Hello Tino CLI**: A basic command-line interface application.

Both applications are accompanied by their respective `.tino` project files (`hello.tino` and `hello cli.tino`), which show exactly how to configure an installer project in the Tino Setup ecosystem.

## Project Structure

* `hello tino.py` - The Python source code for the GUI application.
* `hello.tino` - The Tino Setup project configuration file for packaging the GUI app.
* `hello tino cli.py` - The Python source code for the CLI application.
* `hello cli.tino` - The Tino Setup project configuration file for packaging the CLI app.

## How to use this example

You can use these files to learn how Tino Setup handles both graphical and command-line applications. You can also find these apps in the example folder of Tino Wizard

1. **Review the Code**: Check `hello tino.py` and `hello tino cli.py` to see the simple Python applications.
2. **Review the Config**: Open `hello.tino` and `hello cli.tino` in the Tino Wizard to see how things like app name, icons, installation directories, desktop shortcuts, and localizations are configured.
3. **Build the Installer**: You can build installers for these apps using the Tino Wizard to see the end-to-end process in action!

Enjoy learning how to package your apps with Tino Setup!

## License

The apps are under GNU-GPL V3.
