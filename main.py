#Step 1 (Import all Necessary libraries)
import matplotlib.pyplot as plt
from wordcloud import WordCloud as wc, WordCloud
import pandas as pd
import plotly.graph_objs as go
import plotly.offline as pyo
from plotly.figure_factory import create_table
from plotly.tools import make_subplots
import plotly.express as px

#Step 2 (Import the Data set)

covid = pd.read_csv("covid.csv")
covid_grouped = pd.read_csv("covid_grouped.csv")
covid_deaths = pd.read_csv("coviddeath.csv")

#Step 3(Data set cleaning)

#####################################################################################

covid.columns = covid.columns.str.strip() #This line adds whitespace (spaces, tabs, etc.) to the beginning of all column names in a Pandas DataFrame.
covid['iso_alpha'] = covid['iso_alpha'].str.strip()

cols = ["Population","TotalCases","NewCases", "TotalDeaths", "NewDeaths", "TotalRecovered", "NewRecovered","ActiveCases","Serious,Critical","Tot Cases/1M pop","Deaths/1M pop","TotalTests","Tests/1M pop"]
covid[cols] = covid[cols].fillna(0)

covid['iso_alpha'] = covid['iso_alpha'].str.strip().replace('', 'Unknown')

cols = ["Continent","WHO Region"]
covid[cols] = covid[cols].fillna("Others")


color_scales = [[0,'#000435'],[.5,'#89CFF0'],[1,'#D3D3D3']]
table = create_table(covid, colorscale=color_scales)
pyo.plot(table)

#####################################################################################
covid_grouped = covid_grouped.drop_duplicates()
covid_grouped.columns = covid_grouped.columns.str.strip()
covid_grouped['Date'] = pd.to_datetime(covid_grouped['Date'], errors='coerce')
covid_grouped = covid_grouped.dropna(subset=['Date'])

covid_grouped['iso_alpha'] = covid_grouped['iso_alpha'].astype('string').str.strip().replace('', pd.NA)

covid_grouped = covid_grouped.dropna(subset=['iso_alpha'])
covid_grouped = covid_grouped.sort_values('Date')


#####################################################################################

covid_deaths = covid_deaths.drop_duplicates()
covid_deaths.columns = covid_deaths.columns.str.strip().str.replace(' ','_').str.replace('-','_')
print(covid_deaths.columns.tolist())
covid_deaths["Number_of_COVID_1_Deaths"] = covid_deaths["Number_of_COVID_1_Deaths"].fillna(0)
covid_deaths["Number_of_COVID_1_Deaths"] = (covid_deaths["Number_of_COVID_1_Deaths"].astype(int))
covid_deaths["Number_of_COVID_1_Deaths"] = pd.to_numeric(covid_deaths["Number_of_COVID_1_Deaths"],errors='coerce')
print(covid_deaths.dtypes)


covid_deaths['Flag'] = covid_deaths['Flag'].fillna('')
covid_deaths['is_suppressed'] = covid_deaths['Flag'].str.contains('suppressed', case=False)

#####################################################################################


"""
print(covid.isnull().sum())
print("------------------------------------------")
print(covid_grouped.isnull().sum())
print("------------------------------------------")
print(covid_deaths.isnull().sum())
"""

#Step 4 (Bar Graph compression between covid infected countries in terms of total cases,Death cases,total recovery and total death)

# Create Subplots
fig = make_subplots(
    rows=2,
    cols=2,
    subplot_titles=("Total COVID Cases", "Total COVID Deaths", "Total COVID Recovered","Total COVID Tests")
)

# First Bar Graph (Total Cases)
fig.add_trace(
    go.Bar(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalCases"],
        name="Total Cases",
        marker_color="#FFDB58",
        customdata=covid.head(20)[["Continent"]],
    ),
    row=1,
    col=1
)

# Second Bar Graph (Total Deaths)
fig.add_trace(
    go.Bar(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalDeaths"],
        name="Total Deaths",
        marker_color="#722F37",
        customdata=covid.head(20)[["Continent"]],
    ),
    row=1,
    col=2
)

fig.add_trace(
    go.Bar(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalRecovered"],
        name="Total Recovered",
        marker_color="#5FA052",
        customdata=covid.head(20)[["Continent"]]
    ),
    row=2,
    col=1
)

fig.add_trace(
    go.Bar(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalTests"],
        name="Total Tests",
        marker_color="#E4ADC4",
        customdata=covid.head(20)[["Continent"]],
    ),
    row=2,
    col=2
)

# Update Layout
fig.update_layout(
    title=dict(
        text="<b>COVID-19 Total Cases , Death , Recovery & Test</b>",
        x=0.5,
        xanchor="center",
    ),
    height=800,
    width=1400
)
# Display Graph
fig.write_image("01_bar_overview.jpg", width=1400, height=800, scale=2)
fig.show()

#Step 5 (Data visualization through bubble chart)
fig=make_subplots(
    rows=2,
    cols=2,
    subplot_titles=("Total cases","Total Deaths","Total Recovered","Total Tests"),
    horizontal_spacing=0.20,
    vertical_spacing=0.25
)

fig.add_trace(
    go.Scatter(
        x=covid.head(20)["Continent"],
        y=covid.head(20)["TotalCases"],
        mode="markers",
        marker=dict(
            size=6,
            color=covid.head(20)["TotalCases"],
            showscale=True,
            colorbar=dict(
                title="Total Cases",
                x=0.43,
                y=0.80,
                len=0.32
            ),
        ),
        name="Total Cases",
    ),
    row=1,
    col=1
)

fig.add_trace(
    go.Scatter(
        x=covid.head(20)["Continent"],
        y=covid.head(20)["TotalDeaths"],
        mode="markers",
        marker=dict(
            size=6,
            color=covid.head(20)["TotalDeaths"],
            showscale=True,
            colorbar=dict(
                title="Total Deaths",
                x=1.04,
                y=0.80,
                len=0.33,
            ),
        ),
        name="Total Deaths",
    ),
    row=1,
    col=2
)

fig.add_trace(
    go.Scatter(
        x=covid.head(20)["Continent"],
        y=covid.head(20)["TotalRecovered"],
        mode="markers",
        name="Total Recovered",
        marker=dict(
            size=6,
            color=covid.head(20)["TotalRecovered"],
            showscale=True,
            colorbar=dict(
                title="Total Recovered",
                x=0.43,
                y=0.20,
                len=0.32,
            ),
        ),
    ),
    row=2,
    col=1
)

fig.add_trace(
    go.Scatter(
        x=covid.head(20)["Continent"],
        y=covid.head(20)["TotalTests"],
        mode="markers",
        name="Total Tests",
        marker=dict(
            size=6,
            color=covid.head(20)["TotalTests"],
            colorbar=dict(
                title="Total Tests",
                x=1.04,
                y=0.20,
                len=0.32
            ),
        ),
    ),
    row=2,
    col=2
)

fig.update_layout(
    title=dict(
        text="<b>COVID-19 Total cases in Each continent</b>",
        x=.5,
        xanchor="center",
    ),
    height=800,
    width=1400,
    margin=dict(
        l=70,
        r=180,
        t=100,
        b=70
    ),
    showlegend=False,
)

fig.write_image("02_bubble_continent.jpg", width=1400, height=800, scale=2)
fig.show()

#Step 6(Data visualization through bubble chart country wise)

fig=make_subplots(
    rows=2,
    cols=2,
    subplot_titles=("Total Cases","Total Deaths","Total Recovered","Total Tests"),
    horizontal_spacing=0.18,
    vertical_spacing=0.20
)

fig.add_trace(
    go.Scatter(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalCases"],
        mode="markers",
        marker=dict(
            size=6,
            color=covid.head(20)["TotalCases"],
            colorbar=dict(
                title="Total Cases",
                x=0.47,
                y=0.78,
                len=0.40,
                thickness=15,
                xanchor="center",
                yanchor="middle"
            ),
        ),
        name="Total Cases"
    ),
    row=1,
    col=1
)
fig.add_trace(
    go.Scatter(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalDeaths"],
        mode="markers",
        marker=dict(
            size=6,
            color=covid.head(20)["TotalDeaths"],
            colorbar=dict(
                title="Total Deaths",
                x=1.04,
                y=0.78,
                len=0.40,
                thickness=15,
                xanchor="left",
                yanchor="middle"
            ),
        ),
        name="Total Deaths"
    ),
    row=1,
    col=2
)

fig.add_trace(
    go.Scatter(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalRecovered"],
        mode="markers",
        marker=dict(
            size=6,
            color=covid.head(20)["TotalRecovered"],
            colorbar=dict(
                title="Total Recovered",
                x=0.43,
                y=0.18,
                len=0.40,
                thickness=15,
                xanchor="left",
                yanchor="middle"
            ),
        ),
        name="Total Recovered"
    ),
    row=2,
    col=1
)

fig.add_trace(
    go.Scatter(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalTests"],
        mode="markers",
        marker=dict(
            size=6,
            color=covid.head(20)["TotalTests"],
            colorbar=dict(
                title="Total Tests",
                x=1.04,
                y=0.18,
                len=0.40,
                thickness=15,
                xanchor="left",
                yanchor="middle"
            ),
        ),
        name="Total Tests",
    ),
    row=2,
    col=2
)

fig.update_layout(
    title=dict(
        text="<b>COVID-19 Total Cases in Each Country</b>",
        x=0.5,
        xanchor="center"
    ),
    height=800,
    width=1400,
    margin=dict(
        l=70,
        r=180,
        t=100,
        b=70
    ),
    showlegend=False
)

fig.write_image("03_bubble_country.jpg", width=1400, height=800, scale=2)
fig.show()

#Step 7(Advance data visualization Bar graph for all top Infected Countries)

fig=make_subplots(
    rows=1,
    cols=1,
)

fig.add_trace(
    go.Bar(
        x=covid.head(20)["Country/Region"],
        y=covid.head(20)["TotalCases"],
        name="Total Cases",
        marker=dict(
            color=covid.head(20)["TotalCases"],
            colorscale="blugrn",
            showscale=True
        ),
    ),
    row=1,
    col=1
)

fig.update_layout(
    title=dict(
        text="<b>All infected countries</b>",
        x=0.5,
        xanchor="center"
    ),
    xaxis_title="--- Country ---",
    yaxis_title="--- Total Cases ---",
    height=800,
    width=1400,
)

fig.write_image("04_bar_top_countries.jpg", width=1400, height=800, scale=2)
fig.show()

#step 8 (Country specific covid data visualization)
records=[]
for country,val1,val2,val3,val4 in zip(covid["Country/Region"],covid["TotalCases"],covid["TotalDeaths"],covid["TotalRecovered"],covid["TotalTests"]):
    if(country.lower() == "usa"):
        records = [val1,val2,val3,val4]

fig=make_subplots(
    rows=1,
    cols=1,
    specs=[[{"type": "domain"}]]
)

fig.add_trace(
    go.Pie(
        labels=["Total Cases","Total Deaths","Total Recovered","Total Tests"],
        values=records,
        textinfo="label+percent+value",
        hole=0.45,
        marker=dict(line=dict(color="#FFFFFF", width=2.5)),
        textposition="inside",
        textfont=dict(size=13, color="#FFFFFF", family="Arial, sans-serif"),
        hovertemplate="<b>%{label}</b><br>Count: %{value:,}<br>Share: %{percent}<extra></extra>",
        pull=[0.02, 0.04, 0.02, 0.02],
    )
)

fig.update_layout(
    title=dict(
        text="<b>COVID-19 Statistics — USA</b>",
        xanchor="center",
        x=0.5,
        font=dict(
            size=20
        ),
    ),
    annotations=[
        dict(
            text="<b>USA</b><br>Overview",
            x=0.5,
            y=0.5,
            font=dict(size=15, color="#475569"),
            showarrow=False,
        )
    ],
    margin=dict(t=80, b=80, l=40, r=40),
)

fig.write_image("05_pie_usa.jpg", width=1200, height=800, scale=2)
fig.show()

#Step 9 (Visualization in terms of maps)
fig = px.choropleth(
    covid_grouped,locations="iso_alpha",
    color="Confirmed",
    hover_name="Country/Region",
    color_continuous_scale="Reds",
    title="<b>🌍 COVID-19 Confirmed Cases Over Time</b>",
    labels={"Confirmed": "Confirmed Cases", "iso_alpha": "Country"},
    animation_frame="Date",
)

fig = px.choropleth(
    covid_grouped,locations="iso_alpha",
    color="Confirmed",
    hover_name="Country/Region",
    color_continuous_scale="Reds",
    title="<b>🌍 COVID-19 Confirmed Cases Over Time</b>",
    labels={"Confirmed": "Confirmed Cases", "iso_alpha": "Country"},
    animation_frame="Date",
)

fig.update_layout(
    title=dict(
        x=0.5,
        xanchor="center",
    ),
    geo=dict(
        showframe=False,
        showcoastlines=True,
        coastlinecolor="LightGray",
        showland=True,
        landcolor="#F5F5F5",
        showocean=True,
        oceancolor="#E8F4F8",
        showcountries=True,
        countrycolor="White",
        projection_type="natural earth",
    ),
    coloraxis_colorbar=dict(
        title="Confirmed<br>Cases",
        thickness=15,
        len=0.7,
        ticks="outside",
    ),
    margin=dict(l=0, r=0, t=80, b=0),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
)


fig.layout.updatemenus[0].buttons[0].args[1]["frame"]["duration"] = 200  # ms
fig.layout.updatemenus[0].buttons[0].args[1]["transition"]["duration"] = 100

fig.write_image("06_map_confirmed.jpg", width=1400, height=800, scale=2)
fig.show()

fig = px.choropleth(
    covid_grouped, locations="iso_alpha",
    color="Deaths",
    hover_name="Country/Region",
    color_continuous_scale="Blues",   # <-- changed from "Reds" to "Blues"
    title="<b>🌍 COVID-19 Deaths Cases Over Time</b>",
    labels={"Deaths": "Deaths Cases", "iso_alpha": "Country"},
    animation_frame="Date",
)

fig.update_layout(
    title=dict(
        x=0.5,
        xanchor="center",
    ),
    geo=dict(
        showframe=False,
        showcoastlines=True,
        coastlinecolor="LightGray",
        showland=True,
        landcolor="#F5F5F5",
        showocean=True,
        oceancolor="#E8F4F8",
        showcountries=True,
        countrycolor="White",
        projection_type="natural earth",
    ),
    coloraxis_colorbar=dict(
        title="Deaths<br>Cases",
        thickness=15,
        len=0.7,
        ticks="outside",
    ),
    margin=dict(l=0, r=0, t=80, b=0),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
)

fig.layout.updatemenus[0].buttons[0].args[1]["frame"]["duration"] = 200  # ms
fig.layout.updatemenus[0].buttons[0].args[1]["transition"]["duration"] = 100

fig.write_image("07_map_deaths.jpg", width=1400, height=800, scale=2)
fig.show()

fig = px.choropleth(
    covid_grouped, locations="iso_alpha",
    color="Recovered",
    hover_name="Country/Region",
    color_continuous_scale="Greens",
    title="<b>🌍 COVID-19 Recovered Cases Over Time</b>",
    labels={"Recovered": "Recovered Cases", "iso_alpha": "Country"},
    animation_frame="Date",
)

fig.update_layout(
    title=dict(
        x=0.5,
        xanchor="center",
    ),
    geo=dict(
        showframe=False,
        showcoastlines=True,
        coastlinecolor="LightGray",
        showland=True,
        landcolor="#F5F5F5",
        showocean=True,
        oceancolor="#E8F4F8",
        showcountries=True,
        countrycolor="White",
        projection_type="natural earth",
    ),
    coloraxis_colorbar=dict(
        title="Recovered<br>Cases",
        thickness=15,
        len=0.7,
        ticks="outside",
    ),
    margin=dict(l=0, r=0, t=80, b=0),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
)

fig.layout.updatemenus[0].buttons[0].args[1]["frame"]["duration"] = 200  # ms
fig.layout.updatemenus[0].buttons[0].args[1]["transition"]["duration"] = 100

fig.write_image("08_map_recovered.jpg", width=1400, height=800, scale=2)
fig.show()

#Step 10 (Visualization text using word cloud)
df_filtered = covid_deaths[(covid_deaths['Age_Group'] == 'All ages') & (covid_deaths['State'] != 'US')]

df_filtered = df_filtered.dropna(subset=['Number_of_COVID_1_Deaths'])

condition_totals = df_filtered.groupby('Condition')['Number_of_COVID_1_Deaths'].sum().to_dict()

wc = WordCloud(
    width=1600,
    height=800,
    background_color='black',
    colormap='viridis',
    prefer_horizontal=0.9,
    max_words=100,
    relative_scaling=0.5
)


wc.generate_from_frequencies(condition_totals)

# Plot
plt.figure(figsize=[20, 10])
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.title("Most Frequent COVID-19 Related Death Conditions (by State Totals)", fontsize=24, color='black')
plt.savefig("09_wordcloud.jpg", dpi=200, bbox_inches="tight", facecolor="black")
plt.show()
