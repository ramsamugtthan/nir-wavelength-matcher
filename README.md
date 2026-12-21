        # nir-wavelength-matcher

        Match near-infrared (NIR) absorption peaks (nm) against reference resin signatures.

        Part of a plastic-recycling toolkit focused on resin identification codes (RIC #1-#7), sorting workflows, and contamination checks. Built with the Python 3.10+ standard library (zero external dependencies).

        ## Usage

        ```bash
python3 nir_matcher.py 1135 1408 1662 2125 --tol 20
```

        ## Tests

        ```bash
        python3 -m unittest discover -v
        ```

        ## License

        MIT
