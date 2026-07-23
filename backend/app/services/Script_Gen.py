# ----------------------------------------------------------------------------------
# Tyler Warzynak
# July 8, 2025
# Created for a research project under Dr. Pedro Derosa
# ----------------------------------------------------------------------------------
import os
from elements import *
from random import randint
from datetime import datetime

TEMPLATE_STRUCT_START_7 = '# Set up lattice\n' \
                        'lattice = Hexagonal(22.0724*Angstrom, 25.0*Angstrom)\n\n' \
                        '# Define elements\n'
TEMPLATE_STRUCT_START_4 = '# Set up lattice\n' \
                        'lattice = Hexagonal(12.6416*Angstrom, 21.1*Angstrom)\n\n' \
                        '# Define elements\n'
BASIS_HEADER = '# -------------------------------------------------------------\n' \
                '# Calculator\n' \
                '# -------------------------------------------------------------\n' \
                '#----------------------------------------\n' \
                '# PAW Data Set\n' \
                '#----------------------------------------\n'



def getUserInputs(possibleMetals, possibleMetalSymbols, possibleChalcogens, possibleChalcogenSymbols, LATTICE_SIZE=None, Metal1=None, Metal2=None, Chalcogen=None):
    if LATTICE_SIZE is None:
        while True:
            latSizePrompt = input('Creating an nxn hexagonal lattice. Value of n? ')
            try:
                LATTICE_SIZE = int(latSizePrompt)
                break
            except ValueError:
                print('n must be a positive integer value.')
    if Metal1 is None:
        while True:
            Metal1 = input(f'Which base metal should be used? Options: {possibleMetals}. ').capitalize()
            if Metal1 in possibleMetals:
                Metal1Symbol = possibleMetalSymbols[possibleMetals.index(Metal1)]
                break
            print('Invalid option. Please try again.')
    else:
        Metal1Symbol = possibleMetalSymbols[possibleMetals.index(Metal1)]
    if Metal2 is None:
        while True:
            Metal2 = input(f'Which metal should be used for substitution? Options: {possibleMetals}. ').capitalize()
            if Metal2 in possibleMetals:
                Metal2Symbol = possibleMetalSymbols[possibleMetals.index(Metal2)]
                break
            print('Invalid option. Please try again.')
    else:
        Metal2Symbol = possibleMetalSymbols[possibleMetals.index(Metal2)]
    if Chalcogen is None:
        while True:
            Chalcogen = input(f'Which chalcogen should be used? Options: {possibleChalcogens}. ').capitalize()
            if Chalcogen in possibleChalcogens:
                ChalcogenSymbol = possibleChalcogenSymbols[possibleChalcogens.index(Chalcogen)]
                break
            print('Invalid option. Please try again.')
    else:
        ChalcogenSymbol = possibleChalcogenSymbols[possibleChalcogens.index(Chalcogen)]
    return LATTICE_SIZE, Metal1, Metal1Symbol, Metal2, Metal2Symbol, Chalcogen, ChalcogenSymbol


# ----------------------------------------------------------------------------------
# This function creates randomized structures based on user inputs for # of
# configs and # of atom substitutions
# ----------------------------------------------------------------------------------
def create_random_structures(directoryStart, LATTICE_SIZE=None, Metal1=None, Metal2=None, Chalcogen=None, structureCount=None, metalSubCount=None, sweep=False) -> None:
    # ------------------------------------------------------------------------------
    # Basic structure information, including elements and lattice.
    # ------------------------------------------------------------------------------
    allowedMetals, allowedMetalSymbols = METALS_LIST()
    allowedChalcogens, allowedChalcogenSymbols = CHALCOGENS_LIST()
    LATTICE_SIZE, Metal1, Metal1Symbol, Metal2, Metal2Symbol, Chalcogen, ChalcogenSymbol = getUserInputs(allowedMetals, allowedMetalSymbols, allowedChalcogens, allowedChalcogenSymbols, LATTICE_SIZE, Metal1, Metal2, Chalcogen)
    if structureCount is None:
        structureCount = int(input('How many structures? '))
    if metalSubCount is None:
        metalSubCount = int(input('How many metal substitutions? '))
    
    # Determine which templates to use
    if LATTICE_SIZE == 7:
        TEMPLATE_STRUCT_START = TEMPLATE_STRUCT_START_7
        TEMPLATE_STRUCT_COORDS_PATH = r'Script_Generation\Template_Files\TEMPLATESTRUCTURE7CELL.py'
    elif LATTICE_SIZE == 4:
        TEMPLATE_STRUCT_START = TEMPLATE_STRUCT_START_4
        TEMPLATE_STRUCT_COORDS_PATH = r'Script_Generation\Template_Files\TEMPLATESTRUCTURE4CELL.py'
    
    # Get the template file into memory
    with open(TEMPLATE_STRUCT_COORDS_PATH, 'r') as TEMPLATE:
        TEMPLATE_STRUCT_COORDS = TEMPLATE.read()

    # Generate random configurations of unique substitutions
    for config in range(structureCount):
        replacements, newElements = [], []
        while len(replacements) < metalSubCount:
            subPos = randint(0, LATTICE_SIZE**2 - 1)
            if subPos not in replacements:
                replacements.append(subPos)
        replacements.sort()

        # Gets the positions into a matrix form based on the orientation we are using
        replacementsMatrixForm = sorted([10 * (LATTICE_SIZE - p % LATTICE_SIZE) + (p // LATTICE_SIZE + 1) for p in replacements])

        # Populate the specific configuration list with the metals and chalcogens as necessary
        for ele in range(LATTICE_SIZE**2):
            newElements.append(Metal2 if ele in replacements else Metal1)
        for _ in range(LATTICE_SIZE**2 * 2):
            newElements.append(Chalcogen)

        # Turn the list of elements into a writeable string without all the ' characters
        elementStringWriting = ''
        for char in str(newElements):
            if char != "'":
                elementStringWriting += char

        # Create the file name with my conventions. Feel free to modify if you have a different preference.
        # Ex. Each file will look something like "7x7_WTa3Se_2-11,13,34.py"
        # where 11,13,34 are the matrix positions of Ta atoms.
        if not sweep:
            fileName = f'{Metal1Symbol}{Metal2Symbol}{metalSubCount}{ChalcogenSymbol}_2-'
            for substitution in replacementsMatrixForm:
                fileName += f'{substitution},'
            fileName = f'{LATTICE_SIZE}x{LATTICE_SIZE}_' + fileName[:-1] + '.py'
        else:
            fileName = f'{Metal1Symbol}{Metal2Symbol}{metalSubCount}{ChalcogenSymbol}_2_Sweep{config}'
            fileName = f'{LATTICE_SIZE}x{LATTICE_SIZE}_' + fileName + '.py'
        # Finally, write the configuration to a .py file.
        with open(os.path.join(directoryStart, fileName), 'w+') as newConfig:
            newConfig.write(TEMPLATE_STRUCT_START)
            newConfig.write(f'elements = {elementStringWriting}\n')
            newConfig.write(TEMPLATE_STRUCT_COORDS)
    


def create_sweep_structures(directoryStart):
    allowedMetals, allowedMetalSymbols = METALS_LIST()
    allowedChalcogens, allowedChalcogenSymbols = CHALCOGENS_LIST()
    LAT_SIZE, M1, M1S, M2, M2S, C, CS = getUserInputs(allowedMetals, allowedMetalSymbols,
                                                      allowedChalcogens, allowedChalcogenSymbols)
    create_random_structures(directoryStart, LATTICE_SIZE=LAT_SIZE, Metal1=M1, Metal2=M2,
                             Chalcogen=C, structureCount=1, metalSubCount=0, sweep=True)
    for subs in range(1, LAT_SIZE**2):
        create_random_structures(directoryStart, LATTICE_SIZE=LAT_SIZE, Metal1=M1, Metal2=M2,
                                 Chalcogen=C, structureCount=10, metalSubCount=subs, sweep=True)
    create_random_structures(directoryStart, LATTICE_SIZE=LAT_SIZE, Metal1=M1, Metal2=M2,
                             Chalcogen=C, structureCount=1, metalSubCount=LAT_SIZE**2, sweep=True)
    print(f'Sweep generation done! Files can be found in {directoryStart}.')
    
    
def createBasisSet(structure):
    basis = []
    if 'Molybdenum' in structure:
        basis.append('PAWLDAGPAW.Molybdenum')
    if 'Sulfur' in structure:
        basis.append('PAWLDAGPAW.Sulfur')
    if 'Tungsten' in structure:
        basis.append('PAWLDAGPAW.Tungsten')
    if 'Tantalum' in structure:
        basis.append('PAWLDAGPAW.Tantalum')
    if 'Selenium' in structure:
        basis.append('PAWLDAGPAW.Selenium')
    basisStringWriting = 'basis_set = '
    for char in str(basis):
        if char != "'":
            basisStringWriting += char
    return basisStringWriting



# ----------------------------------------------------------------------------------
# This function takes the .py files that only contain bulk configurations
# and creates the LONI-submittable .py and .sh files in a subdirectory.
# ----------------------------------------------------------------------------------
def process_config_files(directoryStart, directoryEnd) -> None:
    # Get the necessary templates into memory
    with open(r'Script_Generation\Template_Files\TEMPLATEFILE4CELL.py', 'r') as TEMPLATE:
        TEMPLATE_PY_4 = TEMPLATE.read()
    with open(r'Script_Generation\Template_Files\TEMPLATEFILE7CELL.py', 'r') as TEMPLATE:
        TEMPLATE_PY_7 = TEMPLATE.read()
    with open(r'Script_Generation\Template_Files\TEMPLATEBASH.sh', 'r') as TEMPLATE:
        TEMPLATE_SH = TEMPLATE.read()
    allowedMetals, allowedMetalSymbols = METALS_LIST()
    allowedChalcogens, allowedChalcogenSymbols = CHALCOGENS_LIST()

    # Create a new folder to put the current scripts in for cleanliness
    jobTime = str(datetime.now().strftime('%Y-%m-%d_%H.%M.%S'))
    currentJobDir = directoryEnd + "\\" + f'{jobTime}'
    os.makedirs(currentJobDir)

    for py_file in os.listdir(directoryStart):
        # Get the name of each file and the config data
        LATTICE_SIZE = int(py_file[:py_file.find('x')])
        name = py_file.removesuffix('.py') + '_op'

        with open(os.path.join(directoryStart, py_file), 'r') as dataFile:
            structure_data = dataFile.read()

        # Create the new .py file
        if LATTICE_SIZE == 4:
            TEMPLATE_PY = TEMPLATE_PY_4
        elif LATTICE_SIZE == 7:
            TEMPLATE_PY = TEMPLATE_PY_7
        data_template_specific = TEMPLATE_PY.replace('FILENAME', name)
        new_py_file = os.path.join(currentJobDir, name + '.py')
        if LATTICE_SIZE == 4:
            basis_set_writable = createBasisSet(structure_data) + '\n\n'
            with open(new_py_file, 'w+') as converted:
                converted.write(structure_data)
                converted.write(BASIS_HEADER)
                converted.write(basis_set_writable)
                converted.write(data_template_specific)
        elif LATTICE_SIZE == 7:
            with open(new_py_file, 'w+') as converted:
                converted.write(structure_data)
                converted.write(data_template_specific)

        # Create the new .sh file, already formatted with UNIX newline characters
        bash_template_specific = TEMPLATE_SH.replace('FILENAME', name)
        new_bash_file = os.path.join(currentJobDir, name.removeprefix('analysis_') + '.sh')
        with open(new_bash_file, 'w+', newline='\n') as converted:
            converted.write(bash_template_specific)
    print(f'Done! Files can be found in {currentJobDir}.')
