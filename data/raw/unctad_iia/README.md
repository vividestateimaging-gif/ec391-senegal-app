# UNCTAD IIA Navigator (manual step for Cayden)
The IIA Navigator blocks automated access (Cloudflare browser check), so this folder is empty.
1. Open https://investmentpolicy.unctad.org/international-investment-agreements/countries/186/senegal in your browser.
2. Save the page here as `senegal_iia_navigator.html` (File > Save Page As, HTML only), or use the page's export button if it has one and save the file here.
3. Run `python3 -I scripts/t15_policy/clean_unctad_iia.py . <YYYY-MM-DD>` with the date you saved it. It writes data/clean/policy_bits.csv.
4. Add a manifest row for the saved file.
