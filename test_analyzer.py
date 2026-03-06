from exoplanet_analyzer import ExoplanetAnalyzer

analyzer = ExoplanetAnalyzer()
def test_single_planet():
    result = analyzer.analyze_planet("Kepler-22 b")
    print("\nSingle Planet Analysis:\n")
    print(result)


def test_planet_not_found():
    result = analyzer.analyze_planet("FakePlanet123")
    print("\nPlanet Not Found Test:\n")
    print(result)


def test_comparison():
    result = analyzer.compare_planets(["Kepler-22 b", "HD 209458 b"])
    print("\nPlanet Comparison:\n")
    print(result)


if __name__ == "__main__":
    test_single_planet()
    test_planet_not_found()
    test_comparison()