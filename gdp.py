# Nominal GDP (2026 IMF estimates in millions of USD) for all 54 African countries
# Data types used: str (country names), int (GDP in millions & counts), float (billions & percentages)
africa_gdp_millions = {
    "South Africa": 489083,
    "Egypt": 442886,
    "Nigeria": 386671,
    "Algeria": 331894,
    "Morocco": 195632,
    "Angola": 157297,
    "Kenya": 151151,
    "Ghana": 128638,
    "Ethiopia": 127145,
    "Democratic Republic of the Congo": 122281,
    "Ivory Coast": 110446,
    "Tanzania": 96181,
    "Uganda": 72242,
    "Zimbabwe": 65915,
    "Cameroon": 64810,
    "Tunisia": 62738,
    "Libya": 56948,
    "Guinea": 45307,
    "Zambia": 42384,
    "Senegal": 37076,
    "Mali": 34909,
    "Burkina Faso": 32408,
    "Sudan": 30861,
    "Benin": 27410,
    "Gabon": 25993,
    "Chad": 25237,
    "Mozambique": 24769,
    "Niger": 23367,
    "Botswana": 22125,
    "Madagascar": 20975,
    "Republic of the Congo": 19115,
    "Rwanda": 18673,
    "Malawi": 18309,
    "Namibia": 17938,
    "Mauritius": 16944,
    "Somalia": 14820,
    "Equatorial Guinea": 14280,
    "Mauritania": 14264,
    "Togo": 13141,
    "Sierra Leone": 8520,
    "South Sudan": 7983,
    "Burundi": 7606,
    "Eswatini": 6054,
    "Liberia": 5715,
    "Central African Republic": 5079,
    "Djibouti": 4870,
    "Cape Verde": 3389,
    "Lesotho": 3102,
    "The Gambia": 3018,
    "Guinea-Bissau": 2944,
    "Seychelles": 2366,
    "Eritrea": 1982,
    "Comoros": 1728,
    "Sao Tome and Principe": 1123,
}

# Integer calculations
total_countries = len(africa_gdp_millions)
total_gdp_millions = sum(africa_gdp_millions.values())
total_gdp_full_usd = total_gdp_millions * 1_000_000

# Float calculations
total_gdp_billions = float(total_gdp_millions) / 1000.0
average_gdp_billions = total_gdp_billions / float(total_countries)

# Header strings
title = "AFRICA NOMINAL GDP BREAKDOWN (2026)"
divider = "=" * 68

print(divider)
print(title)
print(divider)
print(f"{'Rank':<5} | {'Country':<33} | {'GDP ($B)':>10} | {'Share (%)':>9}")
print("-" * 68)

rank = 1
for country, gdp_m in africa_gdp_millions.items():
    # Convert int (millions) to float (billions) and compute continental share (%)
    gdp_billions = float(gdp_m) / 1000.0
    share_percent = (float(gdp_m) / float(total_gdp_millions)) * 100.0

    print(f"{rank:<5} | {country:<33} | ${gdp_billions:>9.2f} | {share_percent:>8.2f}%")
    rank += 1

print(divider)
print(f"Total African Countries: {total_countries}")
print(f"Total Continental GDP:   ${total_gdp_full_usd:,} (${total_gdp_billions:,.2f} Billion)")
print(f"Average GDP per Country: ${average_gdp_billions:.2f} Billion")
print(divider)
