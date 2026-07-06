from flask import Flask, render_template
import pandas as pd
import plotly.express as px
from flask import send_file
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io

app = Flask(__name__)

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv("data/cleaned_phishing_dataset.csv")
print(df.columns.tolist())
# ==========================================
# DASHBOARD
# ==========================================

@app.route("/")
def dashboard():

    total = len(df)

    phishing = len(df[df["Result"] == -1])

    legitimate = len(df[df["Result"] == 1])

    percentage = round((phishing / total) * 100, 2)

    # -------------------------
    # PIE CHART
    # -------------------------

    pie_df = pd.DataFrame({

        "Category": [

            "Legitimate",

            "Phishing"

        ],

        "Count": [

            legitimate,

            phishing

        ]

    })

    pie = px.pie(

        pie_df,

        values="Count",

        names="Category",

        hole=.65,

        color="Category",

        color_discrete_map={

            "Legitimate":"#00E676",

            "Phishing":"#EF4444"

        }

    )

    pie.update_layout(

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font_color="white",

        legend_title="Website Type",

        margin=dict(

            l=20,

            r=20,

            t=40,

            b=20

        )

    )

    pie_chart = pie.to_html(full_html=False)

    return render_template(

        "dashboard.html",

        total=total,

        phishing=phishing,

        legitimate=legitimate,

        percentage=percentage,

        pie_chart=pie_chart

    )

@app.route("/url-analysis")
def url_analysis():

    # -----------------------------
    # URL Length Chart
    # -----------------------------
    if "URL_Length" in df.columns:

        url_df = df["URL_Length"].value_counts().reset_index()
        url_df.columns = ["URL_Length", "Count"]

        fig1 = px.bar(
            url_df,
            x="URL_Length",
            y="Count",
            color="Count",
            title="URL Length Distribution"
        )

        fig1.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        url_length_chart = fig1.to_html(full_html=False)

    else:
        url_length_chart = "<h3 style='color:red;'>URL_Length column not found</h3>"

    # -----------------------------
    # IP Address Chart
    # -----------------------------
    if "having_IP_Address" in df.columns:

        ip_df = df["having_IP_Address"].value_counts().reset_index()
        ip_df.columns = ["IP Address", "Count"]

        fig2 = px.pie(
            ip_df,
            values="Count",
            names="IP Address",
            hole=0.55,
            title="IP Address Usage"
        )

        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        ip_chart = fig2.to_html(full_html=False)

    else:
        ip_chart = "<h3 style='color:red;'>having_IP_Address column not found</h3>"

    # -----------------------------
    # @ Symbol Chart
    # -----------------------------
    if "having_At_Symbol" in df.columns:

        at_df = df["having_At_Symbol"].value_counts().reset_index()
        at_df.columns = ["At Symbol", "Count"]

        fig3 = px.bar(
            at_df,
            x="At Symbol",
            y="Count",
            color="Count",
            title="@ Symbol Analysis"
        )

        fig3.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        at_chart = fig3.to_html(full_html=False)

    else:
        at_chart = "<h3 style='color:red;'>having_At_Symbol column not found</h3>"

    # -----------------------------
    # Prefix Suffix Chart
    # -----------------------------
    if "Prefix_Suffix" in df.columns:

        prefix_df = df["Prefix_Suffix"].value_counts().reset_index()
        prefix_df.columns = ["Prefix", "Count"]

        fig4 = px.bar(
            prefix_df,
            x="Prefix",
            y="Count",
            color="Count",
            title="Prefix-Suffix Analysis"
        )

        fig4.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        prefix_chart = fig4.to_html(full_html=False)

    else:
        prefix_chart = "<h3 style='color:red;'>Prefix_Suffix column not found</h3>"

    return render_template(
        "url_analysis.html",
        url_length_chart=url_length_chart,
        ip_chart=ip_chart,
        at_chart=at_chart,
        prefix_chart=prefix_chart
    )


@app.route("/security-analysis")
def security_analysis():

    # SSL Final State
    ssl = df["SSLfinal_State"].value_counts().reset_index()
    ssl.columns = ["SSL", "Count"]

    ssl_fig = px.pie(
        ssl,
        values="Count",
        names="SSL",
        hole=0.55,
        title="SSL Final State"
    )

    ssl_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    ssl_chart = ssl_fig.to_html(full_html=False)

    # HTTPS Token
    https = df["HTTPS_token"].value_counts().reset_index()
    https.columns = ["HTTPS", "Count"]

    https_fig = px.bar(
        https,
        x="HTTPS",
        y="Count",
        color="Count",
        title="HTTPS Token Analysis"
    )

    https_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    https_chart = https_fig.to_html(full_html=False)

    # Domain Registration
    domain = df["Domain_registeration_length"].value_counts().reset_index()
    domain.columns = ["Length", "Count"]

    domain_fig = px.bar(
        domain,
        x="Length",
        y="Count",
        color="Count",
        title="Domain Registeration Length"
    )

    domain_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    domain_chart = domain_fig.to_html(full_html=False)

    return render_template(
        "security_analysis.html",
        ssl_chart=ssl_chart,
        https_chart=https_chart,
        domain_chart=domain_chart
    )

@app.route("/risk-insights")
def risk_insights():

    # Age of Domain
    age = df["age_of_domain"].value_counts().reset_index()
    age.columns = ["Age", "Count"]

    age_fig = px.bar(
        age,
        x="Age",
        y="Count",
        color="Count",
        title="Age of Domain"
    )

    age_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    age_chart = age_fig.to_html(full_html=False)

    # Google Index
    google = df["Google_Index"].value_counts().reset_index()
    google.columns = ["Google", "Count"]

    google_fig = px.pie(
        google,
        values="Count",
        names="Google",
        hole=0.55,
        title="Google Index"
    )

    google_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    google_chart = google_fig.to_html(full_html=False)

    # Page Rank
    pagerank = df["Page_Rank"].value_counts().reset_index()
    pagerank.columns = ["Rank", "Count"]

    pagerank_fig = px.bar(
        pagerank,
        x="Rank",
        y="Count",
        color="Count",
        title="Page Rank"
    )

    pagerank_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    pagerank_chart = pagerank_fig.to_html(full_html=False)

    # Web Traffic
    traffic = df["web_traffic"].value_counts().reset_index()
    traffic.columns = ["Traffic", "Count"]

    traffic_fig = px.bar(
        traffic,
        x="Traffic",
        y="Count",
        color="Count",
        title="Web Traffic"
    )

    traffic_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    traffic_chart = traffic_fig.to_html(full_html=False)

    return render_template(
        "risk_insights.html",
        age_chart=age_chart,
        google_chart=google_chart,
        pagerank_chart=pagerank_chart,
        traffic_chart=traffic_chart
    )

# ============================================
# RECOMMENDATIONS
# ============================================

@app.route("/recommendations")
def recommendations():

    return render_template("recommendations.html")

# ==========================================
# DOWNLOAD PDF REPORT
# ==========================================

@app.route("/download-report")
def download_report():

    total = len(df)
    phishing = len(df[df["Result"] == -1])
    legitimate = len(df[df["Result"] == 1])
    percentage = round((phishing / total) * 100, 2)

    buffer = io.BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=letter)

    pdf.setTitle("PhishGuard Report")

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(150, 760, "PhishGuard Analytics Report")

    pdf.setFont("Helvetica", 12)

    pdf.drawString(50,720,f"Total Websites : {total}")
    pdf.drawString(50,695,f"Phishing Websites : {phishing}")
    pdf.drawString(50,670,f"Legitimate Websites : {legitimate}")
    pdf.drawString(50,645,f"Phishing Percentage : {percentage}%")

    pdf.line(50,620,550,620)

    pdf.setFont("Helvetica-Bold",14)
    pdf.drawString(50,595,"Security Recommendations")

    pdf.setFont("Helvetica",12)

    pdf.drawString(60,565,"• Verify URLs before visiting websites.")
    pdf.drawString(60,540,"• Enable Multi-Factor Authentication.")
    pdf.drawString(60,515,"• Avoid clicking suspicious links.")
    pdf.drawString(60,490,"• Keep browsers and antivirus updated.")
    pdf.drawString(60,465,"• Use HTTPS websites only.")

    pdf.line(50,430,550,430)

    pdf.setFont("Helvetica-Bold",14)
    pdf.drawString(50,400,"Common Phishing Indicators")

    pdf.setFont("Helvetica",12)

    pdf.drawString(60,375,"• Long URLs")
    pdf.drawString(60,350,"• IP Address in URL")
    pdf.drawString(60,325,"• Invalid SSL")
    pdf.drawString(60,300,"• Multiple Redirects")
    pdf.drawString(60,275,"• New Domain Registration")

    pdf.save()

    buffer.seek(0)

    return send_file(

        buffer,

        as_attachment=True,

        download_name="PhishGuard_Report.pdf",

        mimetype="application/pdf"

    )
# ==========================================
# EXPORT CSV
# ==========================================

@app.route("/export-csv")
def export_csv():

    return send_file(

        "data/cleaned_phishing_dataset.csv",

        as_attachment=True,

        download_name="cleaned_phishing_dataset.csv"

    )
# ============================================
# RUN SERVER
# ============================================

if __name__ == "__main__":

    app.run(debug=True)