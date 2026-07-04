import csv
import json
from datetime import datetime
from pathlib import Path


class ReportGenerator:
    """
    Generates JSON, CSV and HTML evaluation reports.
    """

    def __init__(self):

        self.report_dir = Path("reports")
        self.report_dir.mkdir(exist_ok=True)

    def generate(self, evaluation_result: dict):

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        json_file = self.report_dir / f"evaluation_{timestamp}.json"
        csv_file = self.report_dir / f"evaluation_{timestamp}.csv"
        html_file = self.report_dir / f"evaluation_{timestamp}.html"

        self._save_json(json_file, evaluation_result)
        self._save_csv(csv_file, evaluation_result)
        self._save_html(html_file, evaluation_result)

        return {
            "json": str(json_file),
            "csv": str(csv_file),
            "html": str(html_file),
        }

    def _save_json(self, filename, data):

        with open(filename, "w", encoding="utf-8") as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False,
            )

    def _save_csv(self, filename, data):

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8",
        ) as f:

            writer = csv.writer(f)

            writer.writerow(["Field", "Value"])

            for key, value in data.items():

                writer.writerow([key, str(value)])

    def _save_html(self, filename, data):

        html = f"""
        <html>

        <head>

            <title>Evaluation Report</title>

            <style>

                body {{
                    font-family: Arial;
                    margin:40px;
                }}

                table {{
                    border-collapse: collapse;
                    width:100%;
                }}

                td,th {{
                    border:1px solid #ccc;
                    padding:8px;
                }}

                th {{
                    background:#f5f5f5;
                }}

            </style>

        </head>

        <body>

            <h1>RAG Evaluation Report</h1>

            <table>

                <tr>
                    <th>Field</th>
                    <th>Value</th>
                </tr>

        """

        for key, value in data.items():

            html += f"""
            <tr>
                <td>{key}</td>
                <td>{value}</td>
            </tr>
            """

        html += """

            </table>

        </body>

        </html>

        """

        with open(
            filename,
            "w",
            encoding="utf-8",
        ) as f:

            f.write(html)


report_generator = ReportGenerator()