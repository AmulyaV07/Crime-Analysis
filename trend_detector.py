def crime_growth(df):

    df["GrowthRate"] = df["TotalCrime"].pct_change() * 100

    return df[["Year", "GrowthRate"]]