import time
import pandas as pd
import numpy as np

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

CITY_DATA = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}

MONTHS = ['january', 'february', 'march', 'april', 'may', 'june']
DAYS   = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']


# ---------------------------------------------------------------------------
# Helper: prompt until valid
# ---------------------------------------------------------------------------

def prompt_until_valid(prompt_text, valid_options):
    """
    Repeatedly prompts the user until they enter one of the valid options.

    Args:
        prompt_text   (str)  : The message shown to the user.
        valid_options (list) : Accepted answers (all lowercase).

    Returns:
        (str) The validated, lower-cased user input.
    """
    while True:
        answer = input(prompt_text).strip().lower()
        if answer in valid_options:
            return answer
        print(f'  Invalid input. Please choose from: {", ".join(valid_options)}\n')


# ---------------------------------------------------------------------------
# get_filters
# ---------------------------------------------------------------------------

def get_filters():
    """
    Asks the user to specify a city and an optional time filter.

    The filter flow follows the project requirements:
      1. Choose city        (Chicago / New York City / Washington)
      2. Choose filter type (month / day / none)
      3a. If month -> choose which month (January-June)
      3b. If day   -> choose which day   (Monday-Sunday)

    Returns:
        city  (str) : lower-cased city name
        month (str) : lower-cased month name, or 'all' if no month filter
        day   (str) : lower-cased day name,   or 'all' if no day filter
    """
    print('\n' + '=' * 50)
    print("  Welcome! Let's explore US Bikeshare Data.")
    print('=' * 50 + '\n')

    # 1. City
    city = prompt_until_valid(
        'Which city would you like to explore?\n'
        '  Options: chicago  /  new york city  /  washington\n> ',
        list(CITY_DATA.keys())
    )

    # 2. Filter type
    filter_type = prompt_until_valid(
        '\nHow would you like to filter the data?\n'
        '  Options: month  /  day  /  none\n> ',
        ['month', 'day', 'none']
    )

    month = 'all'
    day   = 'all'

    # 3a. Month filter
    if filter_type == 'month':
        month = prompt_until_valid(
            '\nWhich month?\n'
            '  Options: january / february / march / april / may / june\n> ',
            MONTHS
        )

    # 3b. Day filter
    elif filter_type == 'day':
        day = prompt_until_valid(
            '\nWhich day of the week?\n'
            '  Options: monday / tuesday / wednesday / thursday / friday / saturday / sunday\n> ',
            DAYS
        )

    print('\n' + '-' * 50)
    print(f'  City   : {city.title()}')
    print(f'  Month  : {month.title()}')
    print(f'  Day    : {day.title()}')
    print('-' * 50 + '\n')

    return city, month, day


# ---------------------------------------------------------------------------
# load_data
# ---------------------------------------------------------------------------

def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and/or day.

    Args:
        city  (str) : name of the city to analyse
        month (str) : month name to filter by, or 'all'
        day   (str) : day name to filter by,   or 'all'

    Returns:
        df (DataFrame) : filtered bikeshare data
    """
    df = pd.read_csv(CITY_DATA[city])

    df['Start Time']  = pd.to_datetime(df['Start Time'])
    df['month']       = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name().str.lower()
    df['hour']        = df['Start Time'].dt.hour

    if month != 'all':
        df = df[df['month'] == MONTHS.index(month) + 1]

    if day != 'all':
        df = df[df['day_of_week'] == day]

    return df


# ---------------------------------------------------------------------------
# Statistics functions
# ---------------------------------------------------------------------------

def time_stats(df):
    """
    Displays statistics on the most frequent times of travel.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    print('\n[1] Most Frequent Times of Travel')
    print('-' * 40)
    start = time.time()

    common_month = MONTHS[df['month'].mode()[0] - 1].title()
    common_day   = df['day_of_week'].mode()[0].title()
    common_hour  = df['hour'].mode()[0]

    print(f'  Most common month      : {common_month}')
    print(f'  Most common day        : {common_day}')
    print(f'  Most common start hour : {common_hour}:00')
    print(f'\n  Computed in {time.time() - start:.4f}s\n')


def station_stats(df):
    """
    Displays statistics on the most popular stations and trip combination.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    print('[2] Most Popular Stations & Trip')
    print('-' * 40)
    start = time.time()

    common_start = df['Start Station'].mode()[0]
    common_end   = df['End Station'].mode()[0]
    common_trip  = (df['Start Station'] + ' -> ' + df['End Station']).mode()[0]

    print(f'  Most common start station : {common_start}')
    print(f'  Most common end station   : {common_end}')
    print(f'  Most common trip          : {common_trip}')
    print(f'\n  Computed in {time.time() - start:.4f}s\n')


def trip_duration_stats(df):
    """
    Displays statistics on total and average trip duration.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    print('[3] Trip Duration')
    print('-' * 40)
    start = time.time()

    total_sec     = int(df['Trip Duration'].sum())
    avg_sec       = df['Trip Duration'].mean()

    t_h, rem      = divmod(total_sec, 3600)
    t_m, t_s      = divmod(rem, 60)
    a_m, a_s      = divmod(int(avg_sec), 60)

    print(f'  Total travel time   : {t_h}h {t_m}m {t_s}s')
    print(f'  Average travel time : {a_m}m {a_s}s')
    print(f'\n  Computed in {time.time() - start:.4f}s\n')


def user_stats(df):
    """
    Displays statistics on bikeshare users: type, gender, and birth year.
    Gender and birth year columns are only available for Chicago and NYC.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    print('[4] User Info')
    print('-' * 40)
    start = time.time()

    # User types
    print('  User type counts:')
    for utype, count in df['User Type'].value_counts().items():
        print(f'    {utype:<20}: {count}')

    # Gender (NYC & Chicago only)
    if 'Gender' in df.columns:
        print('\n  Gender counts:')
        for gender, count in df['Gender'].value_counts().items():
            print(f'    {gender:<20}: {count}')
    else:
        print('\n  Gender data: not available for this city.')

    # Birth year (NYC & Chicago only)
    if 'Birth Year' in df.columns:
        print('\n  Birth year:')
        print(f'    Earliest    : {int(df["Birth Year"].min())}')
        print(f'    Most recent : {int(df["Birth Year"].max())}')
        print(f'    Most common : {int(df["Birth Year"].mode()[0])}')
    else:
        print('  Birth year: not available for this city.')

    print(f'\n  Computed in {time.time() - start:.4f}s\n')


# ---------------------------------------------------------------------------
# Raw data display
# ---------------------------------------------------------------------------

def display_raw_data(df):
    """
    Offers the user the option to view 5 rows of raw data at a time.
    Continues prompting until the user says 'no' or data is exhausted.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    idx        = 0
    total_rows = len(df)

    # Drop helper columns so raw output matches the original CSV columns
    display_df = df.drop(columns=['month', 'day_of_week', 'hour'], errors='ignore')

    while idx < total_rows:
        show = prompt_until_valid(
            '\nWould you like to see 5 rows of raw data? (yes / no)\n> ',
            ['yes', 'no']
        )
        if show == 'no':
            break
        print(display_df.iloc[idx: idx + 5].to_string())
        idx += 5

    if idx >= total_rows:
        print('\n  No more raw data to display.')


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    """
    Entry point. Runs the interactive bikeshare analysis loop.
    After displaying all statistics the user may restart or exit.
    """
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        if df.empty:
            print('\n  No data found for the selected filters. Please try different options.\n')
        else:
            time_stats(df)
            station_stats(df)
            trip_duration_stats(df)
            user_stats(df)
            display_raw_data(df)

        again = prompt_until_valid(
            '\nWould you like to start over? (yes / no)\n> ',
            ['yes', 'no']
        )
        if again == 'no':
            print('\nThanks for exploring US Bikeshare data. Goodbye!\n')
            break


if __name__ == '__main__':
    main()
