# Zigbee OTA index

Zigbee2MQTT uses this index to find firmware updates for DIY devices. Each device project hosts its own firmware in GitHub Releases.

## Connect Zigbee2MQTT

Open **Settings → OTA updates** and paste this URL into **OTA index override file name**. Save the setting and restart Zigbee2MQTT.

```text
https://raw.githubusercontent.com/Elmaranin/zigbee-ota-index/main/index.json
```

## Publish an update

Publish the firmware in its device repository first. Copy the entry from that release's OTA index into [index.json](index.json). Append the entry for a new device model, or replace its previous entry for a new version. Use the full version-specific download URL for the firmware and keep the file size and SHA-512 checksum from the release index.

The [water counter](https://github.com/Elmaranin/water-counter/releases) uses the model ID `XIAO-WaterDual`.
