# ----------------------------------------------------------------------------------
# Tyler Warzynak - twa027@email.latech.edu
# July 16, 2025
# Created for a research project under Dr. Pedro Derosa
#
# ----------------------------------------------------------------------------------
from Script_Gen import *
from Data2CSV import *
from CSV_Analysis import *

# A list of all directories used across scripts
SCRIPTGEN_DIRECTORY_START = r'Script_Generation\PendingConvert'
SCRIPTGEN_DIRECTORY_END = r'Script_Generation\ConvertDone'
DATA2CSV_DIRECTORY_START = r'DataFile2CSV\AutoAddPending'
DATA2CSV_DIRECTORY_END = r'DataFile2CSV'
CSV_ANALYSIS_DIRECTORY_START = r'CSV_Analysis\CSV_AnalysisPending'
CSV_ANALYSIS_DIRECTORY_END = r'CSV_Analysis\CSV_AnalysisDone'


def present_options():
    print("Type 'generate' to create .py files with randomized configurations.")
    print("Type 'process' to create LONI-submittable files (.py and .sh) from configuration files.")
    print("Type 'extract' to transfer and combine data from .out files into a .csv file.")
    print("Type 'analyze' to analyze statistics of .csv files created from the 'extract' function.")
    print("For info on sweeping concentration calculations, type 'sweep help'")
    print("Type 'quit' to end the program.\n")


def present_sweep_options():
    print("Type 'sweep generate' to create a concentration spectrum of .py files with randomized configurations.")
    print("Type 'sweep extract' to transfer data from .out files into .csv files specifically for sweeping calcs.")
    print("Type 'sweep analysis' to analyze statistics of .csv files created from the 'sweep extract' function.")
    
    
while True:
    present_options()
    take_prompt = input('What would you like to do? Choose from the list above. ').lower()
    match take_prompt:
        case 'generate':
            create_random_structures(SCRIPTGEN_DIRECTORY_START)
            print(f'Done! Files can be found in {SCRIPTGEN_DIRECTORY_START}.')
        case 'process':
            process_config_files(SCRIPTGEN_DIRECTORY_START, SCRIPTGEN_DIRECTORY_END)
        case 'extract':
            data_2_csv(DATA2CSV_DIRECTORY_START, DATA2CSV_DIRECTORY_END)
        case 'analyze':
            analyze_csv_files(CSV_ANALYSIS_DIRECTORY_START, CSV_ANALYSIS_DIRECTORY_END)
        case 'quit':
            quit()
        case 'sweep generate':
            create_sweep_structures(SCRIPTGEN_DIRECTORY_START)
        case 'sweep extract':
            sweep_data_2_csv(DATA2CSV_DIRECTORY_START, DATA2CSV_DIRECTORY_END)
        case 'sweep analysis':
            analyze_csv_sweep(CSV_ANALYSIS_DIRECTORY_START, CSV_ANALYSIS_DIRECTORY_END)
        case 'sweep help':
            present_sweep_options()
        case _:
            print('Input not understood. Please try again.')
    print('\n')
