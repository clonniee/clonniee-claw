from pathlib import Path

# PROJECT_ROOT = Path.cwd().resolve() <------------------------------------ for cwd as main root
PROJECT_ROOT = Path(__file__).resolve().parents[2]
print(PROJECT_ROOT)  # for root path as main project folder

IGNORED_DIRS = {
    ".venv",
    "__pycache__",
    ".git",
    "node_modules",
    "dist",
    "build"
}



# search function 
def listFilePaths (fileName : str) :
    a = []
    for path in (Path(PROJECT_ROOT).rglob(fileName)) :
        if  all( parts not  in IGNORED_DIRS for parts in path.parts) :
            a.append(path)
            # print(f"{index + 1}. {str(path.parts)}")

    for index, pths in enumerate(a):
        print(f"{index + 1}. {pths}")        

    if len(a) :    
        path_need = (input("Enter path number to proceed or press q to exit : "))
        if path_need == 'q' : 
            return False
        
        path_need = int(path_need)
        return a[path_need - 1]

    return False


def readFile (fileName : str) -> str :

    path = listFilePaths(fileName)
   
    if path :
        content = path.read_text()
        return content
    else :
        print(f"No file in given ${fileName} path !")
        return "NO file exist !"


def createFile (fileName : str, filePath : str ) :

    path = listFilePaths(fileName)

    if path : 
        return "File already exist !"
    else :

        path = listFilePaths(filePath)
        if path :  
            path =  listFilePaths(filePath) / str(fileName)
            Path(path).touch()

        else : 
            print(f"No {filePath} place exist to create {fileName}")    

def writeFile (fileName : str, filePath : str, content : str  ) :

    path = listFilePaths(fileName)

    if path : 
        return "File already exist !"
    else :

        path = listFilePaths(filePath)
        if path :  
            path =  listFilePaths(filePath) / str(fileName)
            Path(path).write_text(content)
            return "done !"

        else : 
            print(f"No {filePath} place exist to create {fileName}")           

def ListFiles (filename : str ) : 

    path  = listFilePaths(filename)
    try:
        if path : 
            for index, item in enumerate(path.iterdir()):
                if item.is_file():
                    print(f"{index + 1}. file φ(*￣0￣) : {item.name}")

                elif item.is_dir():
                    print(f"{index + 1}. dir （￣︶￣）↗　 : {item.name}")

                else : 
                    print(f'{index + 1}. {item.name}')

            return "These are the files/dir inside your given directory"                
        else :
            msg = (f"No such file or folder exist of name {filename}")
            
            return msg 

    except NotADirectoryError:
        er_msg = (f"Given {filename} is not a directory")   
        return er_msg
    

def SearchFiles(filename : str ) :
    a = []
    for path in (Path(PROJECT_ROOT).rglob(filename)) :
        if  all( parts not  in IGNORED_DIRS for parts in path.parts) :
            a.append(path)
            # print(f"{index + 1}. {str(path.parts)}")

    if len(a) == 0 :
        return 'No such filename exist' 

    for index, pths in enumerate(a):
        print(f"{index + 1}. {pths}") 

    return f'Here are your all paths that contain your {filename}'      


def ProjectTree (filename : str) :
    a = []
    for path in (Path(PROJECT_ROOT).rglob(filename)) :
        if  all( parts not  in IGNORED_DIRS for parts in path.parts) :
            a.append(path)

    if len(a) == 1 :
        print(a[0].name)
        for child in a[0].iterdir():
            print(f"|-{child.name}")

        return 'Here is your desired tree !' 

    elif len(a) > 1 :
        for idx,val in enumerate(a) :
            print(f'{idx + 1}. {val}')

        user_ipt = int(input("Enter path number to proceed on : "))   

        print(a[user_ipt - 1].name)
        for child in a[user_ipt - 1].iterdir():
            print(f"|-{child.name}")

        return 'Here is your desired tree !'      
    else :
        return 'No such filename/uniqueFilename exist'

    
    


