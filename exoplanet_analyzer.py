import os
import io
import requests
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class ExoplanetAnalyzer:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.data = self._load_exoplanet_data()



    def _load_exoplanet_data(self):
        url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+ps&format=csv"
        print("Downloading data...")
        try:
            response = requests.get(url)
            response.raise_for_status()

            df = pd.read_csv(io.StringIO(response.text), low_memory=False)

            columns = [
                "pl_name",
                "hostname",
                "pl_orbper",
                "pl_rade",
                "pl_bmasse",
                "pl_eqt",
                "disc_year",
                "discoverymethod",
            ]

            df = df[columns]
            return df

        except Exception as e:
            print(f"Error loading data: {e}")
            return pd.DataFrame()

    def analyze_planet(self, planet_name):
        """
        Generate analysis for a specific planet.
        """
        planet = self.data[self.data["pl_name"] == planet_name]

        if planet.empty:
            return f"Planet '{planet_name}' not found in dataset."

        planet_data = planet.iloc[0].to_dict()

        prompt = self._create_analysis_prompt(planet_data)

        try:
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are an astrophysics research assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"API Error: {e}"

    def _create_analysis_prompt(self, planet_data):
        """
        Create structured prompt for scientific analysis.
        """

        return f"""
        Provide a concise scientific analysis of the following exoplanet.

        Planet Name: {planet_data.get('pl_name')}
        Host Star: {planet_data.get('hostname')}
        Orbital Period (days): {planet_data.get('pl_orbper')}
        Radius (Earth radii): {planet_data.get('pl_rade')}
        Mass (Earth masses): {planet_data.get('pl_bmasse')}
        Equilibrium Temperature (K): {planet_data.get('pl_eqt')}
        Discovery Year: {planet_data.get('disc_year')}
        Discovery Method: {planet_data.get('discoverymethod')}

        Structure your response into:
        1. Basic Characteristics
        2. Potential Classification
        3. Scientific Significance
        """

    def compare_planets(self, planet_names):
        """
        Compare multiple planets scientifically.
        """

        planets = self.data[self.data["pl_name"].isin(planet_names)]

        if planets.empty:
            return "No matching planets found."

        comparison_data = []

        for _, row in planets.iterrows():
            comparison_data.append({
        "Planet Name": row["pl_name"],
        "Host Star": row["hostname"],
        "Orbital Period (days)": row["pl_orbper"],
        "Radius (Earth radii)": row["pl_rade"],
        "Mass (Earth masses)": row["pl_bmasse"],
        "Equilibrium Temperature (K)": row["pl_eqt"],
        "Discovery Year": row["disc_year"],
        "Discovery Method": row["discoverymethod"]
    })

        prompt = f"""
        Compare the following exoplanets scientifically:

        {comparison_data}

        Structure your comparison into:
        1. Size and Mass Comparison
        2. Orbital Characteristics
        3. Temperature and Habitability
        4. Discovery Context
        """

        try:
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are an astrophysics research assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"API Error: {e}"