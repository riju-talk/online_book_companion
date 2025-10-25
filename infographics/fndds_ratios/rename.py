from os import listdir, rename, path

# Rename files in the directory
directory = './infographics/fndds_ratios/'
for filename in listdir(directory):
    #print(path.isfile(path.join(directory, filename)))
    if(path.isdir(path.join(directory, filename))):
        for filename2 in listdir(path.join(directory, filename)):
            #print(filename2)
            if filename2 == 'violin.html':
                print(filename)
                rename(path.join(directory, filename, 'violin.html'), path.join(directory, filename, 'violin_plot.html'))
                #print('Renamed ' + filename2 + ' to violin_plot.html')"""