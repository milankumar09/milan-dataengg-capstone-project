import nympy as np
import pandas as pd

def load_players(file_path):
    players_df = pd.read_csv(file_path)
    return players_df

def load_matches(file_path):
    matches_df = pd.read_csv(file_path)
    return matches_df

def merge_players_matches(players_df, matches_df):
    merged_df = pd.merge(players_df, matches_df, on='PlayerID', how='inner')
    column_order = ['PlayerID', 'Name', 'Team', 'Role', 'Age', 'MatchID',
                    'Runs', 'Balls', 'Fours', 'Sixes', 'Wickets', 'Catches', 'Date']
    merged_df = merged_df[column_order]
    return merged_df

def total_runs_per_team(merged_df):
    team_runs = merged_df.groupby('Team')['Runs'].sum().reset_index()
    return team_runs

def calculate_strike_rate(merged_df):
    df = merged_df.copy()
    df['StrikeRate'] = (df['Runs'] / df['Balls']) * 100
    result = df[['PlayerID', 'Name', 'Runs', 'Balls', 'StrikeRate']]
    return result

def runs_agg_per_player(merged_df):
    run_stats = merged_df.groupby(['PlayerID', 'Name']).agg(
        mean=('Runs', 'mean'),
        max=('Runs', 'max'),
        min=('Runs', 'min')
    ).reset_index()
    return run_stats

def avg_age_by_role(players_df):
    avg_age = players_df.groupby('Role')['Age'].mean().reset_index()
    return avg_age

def total_matches_per_player(matches_df):
    match_counts = matches_df.groupby('PlayerID')['MatchID'].nunique().reset_index()
    match_counts.rename(columns={'MatchID': 'MatchCount'}, inplace=True)
    return match_counts

def top_wicket_takers(merged_df):
    wicket_totals = merged_df.groupby(['PlayerID', 'Name'])['Wickets'].sum().reset_index()
    top_3 = wicket_totals.sort_values(by='Wickets', ascending=False).head(3).reset_index(drop=True)
    return top_3

def avg_strike_rate_per_team(merged_df):
    df = merged_df.copy()
    df['StrikeRate'] = (df['Runs'] / df['Balls']) * 100
    team_avg_sr = df.groupby('Team')['StrikeRate'].mean().reset_index()
    return team_avg_sr

def catch_to_match_ratio(merged_df):
    total_catches = merged_df.groupby('PlayerID')['Catches'].sum().reset_index()
    total_matches = merged_df.groupby('PlayerID')['MatchID'].nunique().reset_index()
    total_matches.rename(columns={'MatchID': 'Matches'}, inplace=True)
    result = pd.merge(total_catches, total_matches, on='PlayerID')
    result['CatchToMatchRatio'] = result['Catches'] / result['Matches']
    return result[['PlayerID', 'CatchToMatchRatio']]
