import os
import pandas as pd
import numpy as np
from math import sqrt
from datetime import datetime
HEADERLIST_BASE = ['FermiLvl-Avg', 'FermiLvl-StD', 'DirectBG-Avg', 'DirectBG-StD', 'IndirectBG-Avg', 'IndirectBG-Std']


def position2MatrixTuple(pos):
    rowVal = (pos-1)//7 + 1
    colVal = (pos-1) % 7 + 1
    return rowVal, colVal


def hexPeriodicDist(atom1: tuple, atom2: tuple, decimalPlaces=5):
    root3 = 1.7320508
    row1, col1 = atom1
    row2, col2 = atom2
    # Translate the atoms so that atom1 is placed at the center (4,4) and atom2 is adjusted accordingly
    col2, row2 = (col2+(4-col1)-1) % 7 + 1, (row2+(4-row1)-1) % 7 + 1
    # Convert from hexagonal-positional to Cartesian coordinates, treating (1,1) as the origin with unit distance along
    # the horizontal direction
    x1Cart, y1Cart = 4.5, 1.5 * root3
    x2Cart, y2Cart = (col2 - 1) + (row2 - 1) * 0.5, (row2 - 1) * 0.5 * root3
    xCartDist, yCartDist = abs(x2Cart - x1Cart), abs(y2Cart - y1Cart)
    trueDist = sqrt(xCartDist ** 2 + yCartDist ** 2)
    return round(trueDist, decimalPlaces)


def populateDistances(df, taNum):
    largeList, distSet = [], set()
    for config in df.iloc[:, :taNum].itertuples():
        matrixList = [position2MatrixTuple(t) for t in config[1:]]
        distanceList = []
        for l, pos1 in enumerate(matrixList[:-1]):
            for r, pos2 in enumerate(matrixList[l+1:], start=l):
                distanceList.append(hexPeriodicDist(pos1, pos2))
        distanceList.sort()
        distSet.add(tuple(distanceList))
        largeList.append(distanceList)
    return largeList, distSet


def getMetalSubCount(FILE):
    # Recall the .csv filenames look like 'Data_7x7_WTa2Se_2_op.csv'
    taNum = FILE.removeprefix('Data_')
    if 'x' in taNum[:taNum.find('_')]:
        taNum = taNum[(taNum.find('x') + 1)*2:]
    taNum = taNum.removesuffix('.csv').removesuffix('_SWEEP').removesuffix('_op')  # WTa2Se
    dummyVar = ''
    endIndex = taNum.index('_') if '_' in taNum else len(taNum)
    for char in taNum[:endIndex]:
        if char.isnumeric():
            dummyVar += char
    return int(dummyVar)


def calculateFrameStatistics(PDFrame, sigFigs=6):
    fermiMean, fermiStD = PDFrame['FermiLvl'].mean(), PDFrame['FermiLvl'].std()
    directMean, directStD = PDFrame['DirectBG'].mean(), PDFrame['DirectBG'].std()
    indirectMean, indirectStD = PDFrame['IndirectBG'].mean(), PDFrame['IndirectBG'].std()
    statsList = [fermiMean, fermiStD, directMean, directStD, indirectMean, indirectStD]
    return [round(stat, sigFigs) for stat in statsList]


def determineGraphName(FILENAME):
    # File will look like Data_NxN_WTa17Se_2_op_SWEEP.csv
    FILENAME = FILENAME.rstrip('_SWEEP.csv').rstrip('_op').lstrip('Dta_')
    LAT_SIZE = int(FILENAME[:FILENAME.find('x')])
    FILENAME = FILENAME[FILENAME.find('_')+1:]
    graphName, foundNums = '', False
    for position, char in enumerate(FILENAME):
        # Add all non-numeric characters until a numeric character is encountered. Break out of the loop once a non-numeric character is encountered to add the rest of the string on from that position.
        if not char.isnumeric():
            if foundNums:
                break
            graphName += char
        else:
            foundNums = True
    graphName += FILENAME[position:]
    # Now looks like WTaSe_2. Second element will always be the substitution. First character will always be capitalized, so break out after encountering another capital letter.
    for position, char in enumerate(graphName[1:], start=1):
        if char.isupper():
            break
    firstCapPos = position
    subscriptText = f'{LAT_SIZE**2}-x'
    for position, char in enumerate(graphName[firstCapPos+1:], start=firstCapPos+1):
        if char.isupper():
            break
    secondCapPos = position
    graphName = graphName[:secondCapPos] + f'_x' + graphName[secondCapPos:]
    graphName = graphName[:firstCapPos] + '_{' + subscriptText + '}' + graphName[firstCapPos:]
    graphName = '$' + graphName[:-1] + '{98}$'
    return graphName
    

def analyze_csv_files(dirIn, dirOut):
    jobTime = str(datetime.now().strftime('%Y-%m-%d_%H.%M.%S'))
    currentJobDir = dirOut + f'\\{jobTime}'
    os.makedirs(currentJobDir)
    for csv_file in os.listdir(dirIn):
        print(f'Analyzing {csv_file}...', end=" ")
        with open(os.path.join(dirIn, csv_file), 'r') as currentFile:
            CurrentData = pd.read_csv(currentFile)
        # Recall the .csv filenames look like 'Data_7x7_WTa2Se_2_op.csv'
        subNum = getMetalSubCount(csv_file)

        # Calculate all distance pairs between substituted atoms
        distanceListLarge, distanceSet = populateDistances(CurrentData, subNum)

        # Add the distance pairs to their own columns in the DF
        for distanceNum in range(len(distanceListLarge[0])):
            columnName = f'dist{distanceNum + 1}'
            columnData = [distanceListLarge[c][distanceNum] for c in range(len(distanceListLarge))]
            CurrentData[columnName] = np.array(columnData)

        # Calculate statistics for each distance and store them in a new DataFrame
        DataAnalysis = None
        allDistanceTuples = sorted(list(distanceSet))
        for possibleDistance in allDistanceTuples:
            # Create the filter to isolate the distances
            filter_ = CurrentData['dist1'] == possibleDistance[0]
            FilteredData = CurrentData[filter_]
            # Iteratively apply a further filter if each config has multiple associated distances
            if subNum > 2:
                for d in range(1, int((subNum-1) * subNum / 2)):
                    filter_ = FilteredData[f'dist{d+1}'] == possibleDistance[d]
                    FilteredData = FilteredData[filter_]
            statistics = calculateFrameStatistics(FilteredData)
            analyzed_data = [FilteredData.shape[0]] + list(possibleDistance) + statistics
            distanceHeaderList = [f'dist{d+1}' for d in range(int((subNum-1) * subNum / 2))]
            HeaderList = ['# Occurrences'] + distanceHeaderList + HEADERLIST_BASE
            if DataAnalysis is None:
                DataAnalysis = pd.DataFrame([analyzed_data], columns=HeaderList)
            else:
                DataDistance = pd.DataFrame([analyzed_data], columns=HeaderList)
                DataAnalysis = pd.concat([DataAnalysis, DataDistance])
            DataAnalysis.index = range(len(DataAnalysis))

        # Save the populated DataFrame to its own CSV
        thisFilePath = currentJobDir + r'\\' + csv_file[:-4] + '_ANALYZED.csv'
        DataAnalysis.to_csv(thisFilePath, index=True)
        print('Done!')
    print(f'All done! Files can be found in {dirOut}.')


def determineBandgap(PDFrame, threshold=0.001):
    HEADERLIST_PHYSICAL = ['Substitutions', 'Bandgap (eV)', 'Standard Dev (eV)', 'Direct?', 'Indirect?', 'Metallic?']
    TrueFrame = None
    for row in PDFrame.itertuples():
        if row[4] == row[6] == 0:          # Metallic (no bandgap)
            currentData = [row[1], 0, row[7], 0, 0, 1]
        elif row[4] - row[6] < threshold:   # Direct bandgap
            currentData = [row[1], row[4], row[5], 1, 0, 0]
        else:                               # Indirect bandgap
            currentData = [row[1], row[6], row[7], 0, 1, 0]
        if TrueFrame is None:
            TrueFrame = pd.DataFrame([currentData], columns=HEADERLIST_PHYSICAL)
        else:
            CurrentFrame = pd.DataFrame([currentData], columns=HEADERLIST_PHYSICAL)
            TrueFrame = pd.concat([TrueFrame, CurrentFrame])
        TrueFrame.index = range(len(TrueFrame))
    return TrueFrame


def plotData(PDFrame, graphTitle):
    directFilter_ = PDFrame['Direct?'] == 1
    indirectFilter_ = PDFrame['Indirect?'] == 1
    metallicFilter_ = PDFrame['Metallic?'] == 1
    DirectBands, IndirectBands, MetallicBands = PDFrame[directFilter_], PDFrame[indirectFilter_], PDFrame[metallicFilter_]
    graphTitle = graphTitle + ' Bandgap (eV) vs x'
    axis = DirectBands.plot.scatter(x='Substitutions', y='Bandgap (eV)', yerr='Standard Dev (eV)', color='DarkBlue', label='Direct', title=graphTitle)
    IndirectBands.plot.scatter(x='Substitutions', y='Bandgap (eV)', yerr='Standard Dev (eV)', color='Red', label='Indirect', ax=axis)
    MetallicBands.plot.scatter(x='Substitutions', y='Bandgap (eV)', yerr='Standard Dev (eV)', color='Green', label='Metal', ax=axis)
    return axis


def analyze_csv_sweep(dirIn, dirOut):
    # Initialize the saving directory
    jobTime = str(datetime.now().strftime('%Y-%m-%d_%H.%M.%S'))
    currentJobDir = dirOut + f'\\{jobTime}'
    os.makedirs(currentJobDir)

    # For this, we want to have statistics from all .csv files into a single DataFrame
    SweepAnalysis = None
    for csv_file in os.listdir(dirIn):
        print(f'Analyzing {csv_file}...')
        with open(os.path.join(dirIn, csv_file), 'r') as currentFile:
            CurrentData = pd.read_csv(currentFile)
        # Recall the .csv filenames look like 'Data_WTa2Se_2_op_SWEEP.csv'
        subNum = getMetalSubCount(csv_file)
        statistics = calculateFrameStatistics(CurrentData)
        analyzed_data = [subNum] + statistics
        HeaderList = ['Substitutions'] + HEADERLIST_BASE
        if SweepAnalysis is None:
            SweepAnalysis = pd.DataFrame([analyzed_data], columns=HeaderList)
        else:
            CurrentAnalysis = pd.DataFrame([analyzed_data], columns=HeaderList)
            SweepAnalysis = pd.concat([SweepAnalysis, CurrentAnalysis])
        SweepAnalysis.index = range(len(SweepAnalysis))
    thisFilePath = currentJobDir + r'\\' + 'SweepAnalysis.csv'
    SweepAnalysis.to_csv(thisFilePath, index=True)

    # Create the graphs from the main DataFrame
    PhysicalFrame = determineBandgap(SweepAnalysis)
    graphName = determineGraphName(csv_file)
    graph = plotData(PhysicalFrame, graphName)
    graph.figure.savefig(currentJobDir + r'\\' + 'Bandgap Graph.png')

    print(f'All done! Analysis can be found in {dirOut}.')

