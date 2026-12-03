# SiMa.ai's Web Serial Console: Connect to Your SiMa.ai Devkits on the Web

* **Author:** [Timothy Do](mailto:timothy.do@sima.ai)

![Demo](media/demo.gif)

## Introduction: 
The SiMa.ai Web Serial Console is a Web App that allows users to connect to the SiMa.ai Devkits via a Chromium-based browser which supports the [Web Serial](https://developer.mozilla.org/en-US/docs/Web/API/Web_Serial_API) API. It is self contained, meaning the serial console can be run from a Chromium-based web browser without installing any other dependencies!

## Getting Started:
> **Linux users — do this first!** Your account must be in the `dialout` group to access serial devices. Without it, the Devkit **will not appear in the Chrome/Edge serial port picker**, even though `lsusb`/`dmesg` show the adapter and `/dev/ttyUSB0` exists (it is owned `root:dialout`, mode `crw-rw----`). Run:
> ```bash
> sudo usermod -aG dialout $USER
> ```
> then **log out and back in (or reboot)** for the group change to take effect. Verify with `groups | grep dialout`. This step is not needed on macOS or Windows.

1. Clone the repo: <br>
<code>git clone https://github.com/sima-neat/serial</code>

2. Host the Web App: <br>
<code>python app.py</code>

3. Go the Web App to Get Started: <br>
[https://127.0.0.1:5000](https://127.0.0.1:5000)

Alternatively, you can open <code>index.html</code> after cloning the repository if you want to run it locally on your machine.

## Usage: 
### 1. Browser Compatibility

Ensure you are using a modern, Chromium-based web browser that supports the Web Serial API.

* **Recommended:** Google Chrome, Microsoft Edge.

* **Not Supported:** Firefox, Safari.

### 2. Connect Your Devkit

Physically connect your SiMa.ai Devkit to your computer using a USB to Serial cable.

### 3. Launch the Console

Open the `index.html` file in your compatible browser, or navigate to the local server address if you are hosting it (e.g., `http://localhost:8000`).

### 4. Establish a Connection

* Click the **Connect** button located in the command palette at the bottom of the page.

* A browser pop-up will appear asking you to select a serial port. Choose the port corresponding to your SiMa.ai Devkit and click "Connect".

* The application will then automatically check if the device is at a login prompt. If it is, it will attempt to log in for you with the default credentials (`sima`/`edgeai`).

### 5. Using the Interface

Once connected, you can interact with the device in several ways:

* **Directly in the Terminal:** Type commands directly into the terminal window and press `Enter`.

* **Command Palette:** Use the buttons at the bottom for common actions:

  * **Connection:** `Connect`/`Disconnect`, and `Settings` (to change baud rate or flow control).

  * **Commands:** Quick buttons for `Login`, `Networking` (`ifconfig`), `Disk Space` (`df -h`), `Build` (`cat /etc/build`), and `Logout`.

  * **UI Controls:** `Clear` the terminal, toggle `Light/Dark Mode`, and enter `Fullscreen`.

* **Hide Controls:** Click the `[Hide]` button to collapse the command palette for a larger terminal view, especially useful in fullscreen mode.

### 6. Disconnecting

* Click the **Disconnect** button.

* The application will automatically send a `logout` command to the device before closing the connection to ensure a clean session exit.

## Styles

The page loads its styles and scripts from this folder, not from CDNs. developer.sima.ai hosts this page under a Content-Security-Policy that blocks third-party scripts, so a CDN script would leave the page unstyled.

* `tailwind.css` is a Tailwind CSS 3.4.17 build of the classes in `index.html`. After adding or changing Tailwind classes, rebuild it:

  ```bash
  printf '@tailwind base;@tailwind components;@tailwind utilities;' |
    npx tailwindcss@3.4.17 -c tailwind.config.js -i - -o tailwind.css --minify
  ```

* `vendor/` holds xterm.js 5.3.0 (`xterm.js`, `xterm.css`) and xterm-addon-fit 0.8.0 (`xterm-addon-fit.js`), copied from their npm packages, with their MIT licenses.

## Support 
For any questions/feature requests regarding the tool, reach out to Timothy Do ([timothy.do@sima.ai](mailto:timothy.do@sima.ai))
