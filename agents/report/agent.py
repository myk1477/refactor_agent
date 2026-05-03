from pathlib import Path
from jinja2 import Template
import json

from agents.base import BaseAgent

HTML = '''
<html>
<head>
<title>AI Refactor Report</title>
<style>
body { font-family: Arial; padding: 20px; }
table { width:100%; border-collapse: collapse; }
td, th { border:1px solid #ccc; padding:8px; }
</style>
</head>
<body>

<h1>AI Refactor Report</h1>

<table>
<tr>
<th>File</th>
<th>Line</th>
<th>Diff</th>
</tr>

{% for item in items %}
<tr>
<td>{{ item.file }}</td>
<td>{{ item.line }}</td>
<td><pre>{{ item.diff }}</pre></td>
</tr>
{% endfor %}
</table>

</body>
</html>
'''

class ReportAgent(BaseAgent):

    name = "report_agent"

    def execute(self, context):

        reports = Path("reports")
        reports.mkdir(exist_ok=True)

        (reports / "report.json").write_text(
            json.dumps(context["patches"], indent=4, ensure_ascii=False),
            encoding="utf-8"
        )

        html = Template(HTML).render(
            items=context["patches"]
        )

        (reports / "report.html").write_text(
            html,
            encoding="utf-8"
        )

        print("Reports generated")
