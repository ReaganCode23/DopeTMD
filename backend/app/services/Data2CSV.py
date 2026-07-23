import os


def determinePositions(TaPos: list):
    indexList = []
    for t in TaPos:
        index = 7 * (t // 10 - 1) + t % 10
        indexList.append(index)
    indexList.sort()
    return indexList


def createFileString(pos: list, f_lvl: float, directBG: float, indirectBG: float):
    printStr = ''
    for substitution in pos:
        printStr += str(substitution) + ','
    printStr += f'{f_lvl},{directBG},{indirectBG}\n'
    return printStr



def createSweepFileString(f_lvl: float, directBG: float, indirectBG: float):
    printStr = f'{f_lvl},{directBG},{indirectBG}\n'
    return printStr


def addHeaders(nameOfFile, atomCount):
    headerString = ''
    for atom in range(atomCount):
        headerString += f'Position{atom + 1},'
    headerString += 'FermiLvl,DirectBG,IndirectBG\n'
    with open(os.path.join('DataFile2CSV', nameOfFile), 'w+') as dataFile:
        dataFile.write(headerString)


def addSweepHeaders(nameOfFile, atomCount):
    with open(os.path.join('DataFile2CSV', nameOfFile), 'w+') as dataFile:
        dataFile.write('FermiLvl,DirectBG,IndirectBG\n')


def extractNameInfo(FILENAME):
    # 7x7_WTa2Se_2-11,12,13_op.out -> 7x7_WTa2Se_2-11,12,13_op -> WTa2Se_2-11,12,13_op -> WTa2Se_2-11,12,13 -> 'WTa2Se_2' + [11,12,13] + 7
    posData = FILENAME.removesuffix('.out')
    LAT_SIZE = int(posData[:posData.find('x')]) if 'x' in posData[:posData.find('_')] else None
    posData = posData[(posData.find('x') + 1)*2:]
    # See if the structure was geometry-optimized
    optimizedFlag = '_op' if '_op' in posData else ''
    posData = posData.removesuffix('_op')
    dashPos = posData.find('-')
    atomInfo, subs = posData[:dashPos], posData[(dashPos + 1):].split(',')
    subs = determinePositions([int(s) for s in subs])
    return atomInfo, optimizedFlag, len(subs), subs, LAT_SIZE


def extractNameInfoSweep(FILENAME):
    # 7x7_WTa2Se_2_Sweep0_op.out -> 7x7_WTa2Se_2_Sweep0_op -> 7x7_WTa2Se_2 -> WTa21Se_2 + 7
    posData = FILENAME.removesuffix('.out')
    optimizedFlag = '_op' if '_op' in posData else ''
    posData = posData[:posData.find('_Sweep')]
    LAT_SIZE = int(posData[:posData.find('x')]) if 'x' in posData[:posData.find('_')] else None
    posData = posData[(posData.find('x') + 1)*2:]
    # Get how many atom substitutions there were by staring to count at the first index
    subString, foundNums = '', False
    for char in posData:
        if char.isnumeric():
            subString += char
            foundNums = True
        elif foundNums:
            break
    atomInfo = posData
    return atomInfo, optimizedFlag, int(subString), LAT_SIZE


def getValues(DIR, FILENAME):
    fLvl = dBG = iBG = None
    with open(os.path.join(DIR, FILENAME), 'r') as myFile:
        for line in myFile.readlines():
            if 'Fermi level' in line:
                fLvl = abs(float(line.lstrip('| Fermi Level = ').rstrip('|\n')))
            if 'Direct band gap' in line:
                dBG = line.lstrip('Direct band gap  = ')
                dBG = float(dBG[:-4])
            if 'Indirect band gap' in line:
                iBG = line.lstrip('Indirect band gap = ')
                iBG = float(iBG[:-4])
            if all(param is not None for param in [fLvl, dBG, iBG]):
                myFile.close()
    return fLvl, dBG, iBG


def data_2_csv(DIRin, DIRout) -> None:
    numFiles = len(os.listdir(DIRin))
    print(f'Analyzing {numFiles} files...')
    infoList = [round(numFiles*(i+1)/10) for i in range(10)]
    for fileNum, pyFile in enumerate(os.listdir(DIRin)):
        if fileNum in infoList:
            print((infoList.index(fileNum)+1)*10, '% done.')
        # Use the file name to get general structure information
        atomContentInfo, is_optimized, numSubs, subs, latSize = extractNameInfo(pyFile)
        fermiLvl, directBG, indirectBG = getValues(DIRin, pyFile)
        if latSize is not None:
            fileToOpen = f'Data_{latSize}x{latSize}_{atomContentInfo}{is_optimized}.csv'
        else:
            fileToOpen = f'Data_{atomContentInfo}{is_optimized}.csv'
        if fileToOpen not in os.listdir(DIRout):
            addHeaders(fileToOpen, numSubs)
        with open(os.path.join(DIRout, fileToOpen), 'a+') as dataFile:
            dataFile.write(createFileString(subs, fermiLvl, directBG, indirectBG))
    print(f'Done! .csv files updated in {DIRout}.')


def sweep_data_2_csv(DIRin, DIRout) -> None:
    numFiles = len(os.listdir(DIRin))
    print(f'Analyzing {numFiles} files...')
    infoList = [round(numFiles*(i+1)/10) for i in range(10)]
    for fileNum, pyFile in enumerate(os.listdir(DIRin)):
        if fileNum in infoList:
            print((infoList.index(fileNum)+1)*10, '% done.')
        # Use the file name to get general structure information
        atomContentInfo, is_optimized, numSubs, latSize = extractNameInfoSweep(pyFile)
        fermiLvl, directBG, indirectBG = getValues(DIRin, pyFile)
        fileToOpen = f'Data_{latSize}x{latSize}_{atomContentInfo}{is_optimized}_SWEEP.csv'
        if fileToOpen not in os.listdir(DIRout):
            addSweepHeaders(fileToOpen, numSubs)
        with open(os.path.join(DIRout, fileToOpen), 'a+') as dataFile:
            dataFile.write(createSweepFileString(fermiLvl, directBG, indirectBG))
    print(f'Done! .csv files updated in {DIRout}.')
