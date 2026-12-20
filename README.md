# Zigbee OTA index

ZHA and Zigbee2MQTT use this index to find firmware updates for DIY devices. Each device project hosts its own firmware in GitHub Releases.

## Connect ZHA

Merge this into the existing `zha` section in Home Assistant's `configuration.yaml`, keeping any custom quirk settings. Restart Home Assistant and allow time for the device to query for updates.

```yaml
zha:
  zigpy_config:
    ota:
      extra_providers:
        - type: z2m
          url: https://raw.githubusercontent.com/elmaranin-sh/zigbee-ota-index/main/index.json
```

## Connect Zigbee2MQTT

Open **Settings → OTA updates** and paste this URL into **OTA index override file name**. Save the setting and restart Zigbee2MQTT.

```text
https://raw.githubusercontent.com/elmaranin-sh/zigbee-ota-index/main/index.json
```

## Publish an update

Publish the firmware and its `index.json` in the device repository's latest GitHub release. The wrapper checks the release indexes in [sources.txt](sources.txt) every 15 minutes. It copies their image metadata into [index.json](index.json) for Zigbee2MQTT. If a source fails, the last published index stays available.

The [water counter](https://github.com/elmaranin-sh/water-counter/releases) and [bathroom door](https://github.com/elmaranin-sh/bathroom-door/releases) are registered. To add another device project, add its stable release index URL to `sources.txt` once.

The [sync workflow](https://github.com/Elmaranin/zigbee-ota-index/actions/workflows/sync-index.yml) also runs when the source list changes. You can run it on demand for an immediate refresh. GitHub may pause scheduled workflows after 60 days of repository inactivity. [GitHub schedule limits](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
