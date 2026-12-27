# rules

Detection rules for the PHLIPPED framework. Reference implementation in **Wazuh** (XML); a portable, Sigma-style YAML description of each rule sits in its detection object. Real Sigma ports are future work.

Each detection is `PHL-D-NNN` and covers one or more techniques `PHL-T-NNN` in [`data/techniques`](../data/techniques); its Wazuh rules have numeric IDs (100200 and up), grouped under a `<!-- PHL-D-NNN -->` comment. The portable form of each detection is the `logic`
field of its object in [`data/detections`](../data/detections).

## Layout

```
wazuh/phlipped_rules.xml   # Wazuh rules, validated by ../lab/validate.py
```

The file name matters: Wazuh loads every rule file in one name-sorted list, so it must sort
after the stock `0xxx` ruleset or its `if_sid` parents do not exist yet.

## License

MIT.

## Privacy

PHL-D-003 correlates badge reads per card UID, and in production each UID belongs to an employee. Running it means processing personal data about where people go and when. Under the GDPR that needs a lawful basis (usually legitimate interest, Art. 6(1)(f), documented in a balancing test), very likely a data protection impact assessment (Art. 35) because it's systematic monitoring of staff, a retention limit on the access-control events, and telling staff the monitoring exists. Workplace monitoring may also need to go through the works council or follow the national labour rules. The lab samples use made-up UIDs and no real people.
