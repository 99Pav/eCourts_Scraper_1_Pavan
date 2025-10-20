"""
ecourts_api.py - Simulated data provider with many Indian states for offline demo.
"""

import datetime

class EcourtsAPI:
    def __init__(self, base_url="https://services.ecourts.gov.in/ecourtindia_v6/", simulated=True):
        self.base_url = base_url
        self.simulated = simulated
        # A broad list of Indian states and union territories with short codes
        self._states = [
            {"code": "01", "name": "Andhra Pradesh"},
            {"code": "02", "name": "Arunachal Pradesh"},
            {"code": "03", "name": "Assam"},
            {"code": "04", "name": "Bihar"},
            {"code": "05", "name": "Chhattisgarh"},
            {"code": "06", "name": "Goa"},
            {"code": "07", "name": "Gujarat"},
            {"code": "08", "name": "Haryana"},
            {"code": "09", "name": "Himachal Pradesh"},
            {"code": "10", "name": "Jharkhand"},
            {"code": "11", "name": "Karnataka"},
            {"code": "12", "name": "Kerala"},
            {"code": "13", "name": "Madhya Pradesh"},
            {"code": "14", "name": "Maharashtra"},
            {"code": "15", "name": "Manipur"},
            {"code": "16", "name": "Meghalaya"},
            {"code": "17", "name": "Mizoram"},
            {"code": "18", "name": "Nagaland"},
            {"code": "19", "name": "Odisha"},
            {"code": "20", "name": "Punjab"},
            {"code": "21", "name": "Rajasthan"},
            {"code": "22", "name": "Sikkim"},
            {"code": "23", "name": "Tamil Nadu"},
            {"code": "24", "name": "Telangana"},
            {"code": "25", "name": "Tripura"},
            {"code": "26", "name": "Uttar Pradesh"},
            {"code": "27", "name": "Uttarakhand"},
            {"code": "28", "name": "West Bengal"},
            {"code": "29", "name": "Andaman and Nicobar Islands"},
            {"code": "30", "name": "Chandigarh"},
            {"code": "31", "name": "Dadra and Nagar Haveli and Daman and Diu"},
            {"code": "32", "name": "Delhi"},
            {"code": "33", "name": "Jammu and Kashmir"},
            {"code": "34", "name": "Ladakh"},
            {"code": "35", "name": "Lakshadweep"},
            {"code": "36", "name": "Puducherry"}
        ]

        # Minimal sample districts for some states; others have placeholder district entries
        self._districts = {
            "01": [{"code": "0101", "name": "Visakhapatnam"}, {"code": "0102", "name": "Vijayawada"}],
            "03": [{"code": "0301", "name": "Guwahati"}, {"code": "0302", "name": "Dibrugarh"}],
            "04": [{"code": "0401", "name": "Patna"}, {"code": "0402", "name": "Gaya"}],
            "11": [{"code": "1101", "name": "Bengaluru"}, {"code": "1102", "name": "Mysuru"}],
            "12": [{"code": "1201", "name": "Thiruvananthapuram"}, {"code": "1202", "name": "Kochi"}],
            "14": [{"code": "1401", "name": "Mumbai"}, {"code": "1402", "name": "Pune"}],
            "23": [{"code": "2301", "name": "Chennai"}, {"code": "2302", "name": "Madurai"}],
            "24": [{"code": "2401", "name": "Hyderabad"}, {"code": "2402", "name": "Warangal"}],
            "26": [{"code": "2601", "name": "Lucknow"}, {"code": "2602", "name": "Kanpur"}],
            # placeholders for remaining states
        }
        # Ensure every state has at least one district (use state name as district placeholder if missing)
        for s in self._states:
            if s['code'] not in self._districts:
                code = s['code'] + "01"
                self._districts[s['code']] = [{"code": code, "name": f"{s['name']} Main District"}]

        # Sample court complexes for districts (some realistic, others generic)
        self._complexes = {
            "0101": [{"code": "C0101A", "name": "Visakhapatnam Main Complex"}],
            "1101": [{"code": "C1101A", "name": "Bengaluru Central Complex"}],
            "1201": [{"code": "C1201A", "name": "Thiruvananthapuram Complex"}],
            "1401": [{"code": "C1401A", "name": "Mumbai City Complex"}],
            "2301": [{"code": "C2301A", "name": "Chennai Central Complex"}],
            "2401": [{"code": "C2401A", "name": "Hyderabad City Complex"}],
            "2601": [{"code": "C2601A", "name": "Lucknow Bench Complex"}]
        }
        # For any district missing, create a generic complex
        for dlist in self._districts.values():
            for d in dlist:
                if d['code'] not in self._complexes:
                    self._complexes[d['code']] = [{"code": f"C{d['code']}A", "name": f"{d['name']} Court Complex"}]

        # Sample courts inside complexes
        self._courts = {}
        for comp_code, comps in self._complexes.items():
            courts = []
            for i, comp in enumerate(comps, start=1):
                courts.append({"code": f"{comp_code}_CRT_{i}", "name": f"{comp['name']} - Court {i}"})
                courts.append({"code": f"{comp_code}_CRT_{i+10}", "name": f"{comp['name']} - Court {i+10}"})
            self._courts[comp_code] = courts

    def get_states(self):
        return self._states

    def get_districts(self, state_code):
        return self._districts.get(state_code, [])

    def get_complexes(self, district_code):
        return self._complexes.get(district_code, [])

    def get_courts(self, complex_code):
        return self._courts.get(complex_code, [])

    def generate_sample_causelist_html(self, court_code, date_str, mode='civ'):
        # create a sample HTML cause list for the requested court_code and date
        date_display = datetime.datetime.now().strftime("%d-%m-%Y")
        rows = []
        # create varied case entries, include some realistic CNR-like strings for testing
        sample_cnrs = [f"CNR{court_code[-4:]}{i:04d}{date_str[-4:]}" for i in range(1,8)]
        for i, cnr in enumerate(sample_cnrs, start=1):
            rows.append(f"<tr><td>{i}</td><td>{cnr}</td><td>Petitioner {i}</td><td>Respondent {i}</td><td>{court_code}</td></tr>")
        rows_html = "\n".join(rows)
        html = f"""<!doctype html>
<html>
<head><meta charset='utf-8'><title>Simulated Cause List - {court_code} - {date_display}</title></head>
<body>
<h1>Simulated Cause List - {court_code}</h1>
<p>Date: {date_display}</p>
<table border='1' cellpadding='6' cellspacing='0'>
<thead><tr><th>Serial No.</th><th>CNR / Case No.</th><th>Petitioner</th><th>Respondent</th><th>Court</th></tr></thead>
<tbody>
{rows_html}
</tbody>
</table>
</body>
</html>"""
        return html
