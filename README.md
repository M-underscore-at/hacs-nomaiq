# Noma IQ integration for Home Assistant

## About

This integration exposes devices from the Noma IQ app through the Ayla cloud. Supported devices include:

- Garage door opener and its light
- AY028MHA1 dehumidifier: power, humidity target and reading, mode, fan speed, tank and fault alerts
- AY028MHU1 humidifier (Noma iQ 4 L ultrasonic): power, mist output and temperature, timer (Off, 2, 4, 8 hours), Dim/Bright unit lights, water tank and filter alerts
- Smart plugs with writable outlet properties, including `plug-2`

See the [AY028MHU1 property notes](docs/technical.md#ay028mhu1-humidifier) for settings still being mapped. To identify other devices, use the diagnostics download and [state capture service](docs/capturing-device-states.md).

## Installation

Install it through the Home Assistant Marketplace (formerly HACS).

### Requirements

In order to set up this integration you will need:

- Home Assistant 2026.11 or newer. On older versions, add this repository as a [HACS custom repository](https://hacs.xyz/docs/faq/custom_repositories) instead.
- A GitHub account, which the Marketplace asks you to connect when you add a custom repository.

### Marketplace installation

1. Go to **Settings > Marketplace**.
2. Select **Add from link**.
3. Enter `https://github.com/M-underscore-at/hacs-nomaiq` and select **Add**. If asked for a type, choose Integration.
4. Open the repository in the list, install it, then restart Home Assistant.

You can also use this button:

[![Open your Home Assistant instance and open a repository inside the Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=M-underscore-at&repository=https%3A%2F%2Fgithub.com%2FM-underscore-at%2Fhacs-nomaiq&category=integration)

## Home Assistant Integration

[![Open your Home Assistant instance and start setting up a new integration of a specific brand.](https://my.home-assistant.io/badges/brand.svg)](https://my.home-assistant.io/redirect/brand/?brand=+Noma+IQ)

After installation, setup the integration via the web UI like any other integration. When prompted, provide the following:

- Username: your username to log into the Noma IQ app
- Password: your password to log into the Noma IQ app

### Troubleshooting

If you are having issues connecting, make sure your credentials are correct using the Noma IQ in your mobile app. If you're still having trouble, you can open a new issue here: https://github.com/M-underscore-at/hacs-nomaiq/issues/new

## Contributions

Contributions are welcome!

## Credits

This is a community fork of [mnfjorge/hacs-nomaiq](https://github.com/mnfjorge/hacs-nomaiq), built mainly on tszulc's fork. Other forks (markosluga, dnlbck, bains9, elynch303, goofee76, kiddkao, Teasecake) were reviewed, but their code isn't included yet.

- [tszulc](https://github.com/tszulc/hacs-nomaiq): humidifier, dehumidifier and plug support, availability handling, diagnostics and tests.
- [gravyflex/noma-iq-homeassistant](https://github.com/gravyflex/noma-iq-homeassistant): dehumidifier property mapping.

The humidifier timer mapping was captured from a real AY028MHU1 device.
