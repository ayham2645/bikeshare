import time
import pandas as pd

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
# Helper
# ---------------------------------------------------------------------------

def prompt_until_valid(prompt_text, valid_options):
    """
    Repeatedly prompt the user until a valid option is entered.

    Args:
        prompt_text   (str)  : Message displayed to the user.
        valid_options (list) : List of accepted lowercase strings.

    Returns:
        (str) The validated, lower-cased user input.
    """
    while True:
        user_input = input(prompt_text).strip().lower()
        if user_input in valid_options:
            return user_input
        print('  Invalid input. Please choose from: {}\n'.format(', '.join(valid_options)))


# ---------------------------------------------------------------------------
# get_filters
# ---------------------------------------------------------------------------

def get_filters():
    """
    Ask the user to specify a city, month, and day to analyze.

    The user first picks a city, then chooses a filter type:
      - 'both'  : filter by month AND day
      - 'month' : filter by month only
      - 'day'   : filter by day only
      - 'none'  : no time filter applied

    Returns:
        city  (str) : lower-cased city name
        month (str) : lower-cased month name, or 'all' for no month filter
        day   (str) : lower-cased day name,   or 'all' for no day filter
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

    # 2. Filter type — user can now filter by both month AND day
    filter_type = prompt_until_valid(
        '\nHow would you like to filter the data?\n'
        '  Options: month  /  day  /  both  /  none\n> ',
        ['month', 'day', 'both', 'none']
    )

    month = 'all'
    day   = 'all'

    # 3. Ask for month if filter is 'month' or 'both'
    if filter_type in ['month', 'both']:
        month = prompt_until_valid(
            '\nWhich month?\n'
            '  Options: january / february / march / april / may / june\n> ',
            MONTHS
        )

    # 4. Ask for day if filter is 'day' or 'both'
    if filter_type in ['day', 'both']:
        day = prompt_until_valid(
            '\nWhich day of the week?\n'
            '  Options: monday / tuesday / wednesday / thursday / friday / saturday / sunday\n> ',
            DAYS
        )

    print('\n' + '-' * 50)
    print('  City   : {}'.format(city.title()))
    print('  Month  : {}'.format(month.title()))
    print('  Day    : {}'.format(day.title()))
    print('-' * 50 + '\n')

    return city, month, day


# ---------------------------------------------------------------------------
# load_data
# ---------------------------------------------------------------------------

def load_data(city, month, day):
    """
    Load data for the specified city and filter by month and/or day.

    Args:
        city  (str) : name of the city to analyse
        month (str) : month name to filter by, or 'all' for no filter
        day   (str) : day name to filter by,   or 'all' for no filter

    Returns:
        df (DataFrame) : filtered bikeshare data
    """
    df = pd.read_csv(CITY_DATA[city])

    # Convert Start Time to datetime and extract useful columns
    df['Start Time']       = pd.to_datetime(df['Start Time'])
    df['month_number']     = df['Start Time'].dt.month
    df['day_of_week_name'] = df['Start Time'].dt.day_name().str.lower()
    df['start_hour']       = df['Start Time'].dt.hour

    # Apply month filter
    if month != 'all':
        df = df[df['month_number'] == MONTHS.index(month) + 1]

    # Apply day filter
    if day != 'all':
        df = df[df['day_of_week_name'] == day]

    return df


# ---------------------------------------------------------------------------
# Statistics functions
# ---------------------------------------------------------------------------

def time_stats(df):
    """
    Display statistics on the most frequent times of travel.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    print('\n[1] Most Frequent Times of Travel')
    print('-' * 40)
    start_time = time.time()

    most_common_month = MONTHS[df['month_number'].mode()[0] - 1].title()
    most_common_day   = df['day_of_week_name'].mode()[0].title()
    most_common_hour  = df['start_hour'].mode()[0]

    print('  Most common month      : {}'.format(most_common_month))
    print('  Most common day        : {}'.format(most_common_day))
    print('  Most common start hour : {}:00'.format(most_common_hour))
    print('\n  Computed in {:.4f}s\n'.format(time.time() - start_time))


def station_stats(df):
    """
    Display statistics on the most popular stations and trip combination.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    print('[2] Most Popular Stations & Trip')
    print('-' * 40)
    start_time = time.time()

    most_common_start_station = df['Start Station'].mode()[0]
    most_common_end_station   = df['End Station'].mode()[0]
    most_common_trip          = (df['Start Station'] + ' -> ' + df['End Station']).mode()[0]

    print('  Most common start station : {}'.format(most_common_start_station))
    print('  Most common end station   : {}'.format(most_common_end_station))
    print('  Most common trip          : {}'.format(most_common_trip))
    print('\n  Computed in {:.4f}s\n'.format(time.time() - start_time))


def trip_duration_stats(df):
    """
    Display statistics on total and average trip duration.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    print('[3] Trip Duration')
    print('-' * 40)
    start_time = time.time()

    total_seconds        = int(df['Trip Duration'].sum())
    average_seconds      = int(df['Trip Duration'].mean())

    total_hours,   remainder_seconds = divmod(total_seconds, 3600)
    total_minutes, total_secs        = divmod(remainder_seconds, 60)
    average_minutes, average_secs    = divmod(average_seconds, 60)

    print('  Total travel time   : {}h {}m {}s'.format(total_hours, total_minutes, total_secs))
    print('  Average travel time : {}m {}s'.format(average_minutes, average_secs))
    print('\n  Computed in {:.4f}s\n'.format(time.time() - start_time))


def user_stats(df):
    """
    Display statistics on bikeshare users including type, gender, and birth year.
    Gender and birth year are only available for Chicago and New York City.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    print('[4] User Info')
    print('-' * 40)
    start_time = time.time()

    # User type counts
    print('  User type counts:')
    for user_type, user_count in df['User Type'].value_counts().items():
        print('    {:<20}: {}'.format(user_type, user_count))

    # Gender counts — only available for NYC and Chicago
    if 'Gender' in df.columns:
        print('\n  Gender counts:')
        for gender_type, gender_count in df['Gender'].value_counts().items():
            print('    {:<20}: {}'.format(gender_type, gender_count))
    else:
        print('\n  Gender data: not available for this city.')

    # Birth year stats — only available for NYC and Chicago
    if 'Birth Year' in df.columns:
        earliest_birth_year    = int(df['Birth Year'].min())
        most_recent_birth_year = int(df['Birth Year'].max())
        most_common_birth_year = int(df['Birth Year'].mode()[0])
        print('\n  Birth year:')
        print('    Earliest    : {}'.format(earliest_birth_year))
        print('    Most recent : {}'.format(most_recent_birth_year))
        print('    Most common : {}'.format(most_common_birth_year))
    else:
        print('  Birth year: not available for this city.')

    print('\n  Computed in {:.4f}s\n'.format(time.time() - start_time))


# ---------------------------------------------------------------------------
# Raw data display
# ---------------------------------------------------------------------------

def display_raw_data(df):
    """
    Display 5 rows of raw data at a time upon user request.
    Continues until the user says 'no' or all rows have been shown.

    Args:
        df (DataFrame) : filtered bikeshare data
    """
    row_index  = 0
    total_rows = len(df)

    # Remove helper columns so output matches original CSV structure
    display_df = df.drop(columns=['month_number', 'day_of_week_name', 'start_hour'], errors='ignore')

    while row_index < total_rows:
        show_raw = prompt_until_valid(
            '\nWould you like to see 5 rows of raw data? (yes / no)\n> ',
            ['yes', 'no']
        )
        if show_raw == 'no':
            break
        print(display_df.iloc[row_index: row_index + 5].to_string())
        row_index += 5

    if row_index >= total_rows:
        print('\n  No more raw data to display.')


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    """
    Run the interactive bikeshare data analysis program.
    Loops until the user chooses to exit.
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

        restart = prompt_until_valid(
            '\nWould you like to start over? (yes / no)\n> ',
            ['yes', 'no']
        )
        if restart == 'no':
            print('\nThanks for exploring US Bikeshare data. Goodbye!\n')
            break


if __name__ == '__main__':
    main()
