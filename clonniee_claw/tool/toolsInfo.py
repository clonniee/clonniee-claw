from clonniee_claw.tool.Tools import readFile,createFile,writeFile,ListFiles,SearchFiles,ProjectTree

all_tools = {
    "readFile" : readFile,
    "createFile" : createFile,
    "writeFile" : writeFile,
    "ListFiles" : ListFiles,
    "SearchFiles" : SearchFiles,
    "ProjectTree" : ProjectTree
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "readFile",
            "description":""" Read a file inside the workspace.
                              Only provide a filename or a path relative to the workspace root.
                              Never provide an absolute path.
                        """,
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {
                        "type": "string"
                    }
                },
                "required": ["filepath"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "createFile",
            "description":""" Creates a file of given extension on given workspace.
                              Only provide a filename and a file place or a path to the workspace root.
                              Never provide an absolute path.
                        """,
            "parameters": {
                 "type": "object",
                "properties": {
                    "fileName": {
                        "type": "string"
                    },
                    "filePath": {
                        "type": "string"
                    }
                },
                "required": ["fileName", "filePath"]
                        }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "writeFile",
            "description":""" Write a file of given extension on given workspace.
                              Only provide a filename and content can of any choice and a file place or a path to the workspace root.
                              Use when there is need to write content.
                              Never provide an absolute path.
                        """,
            "parameters": {
                 "type": "object",
                "properties": {
                    "fileName": {
                        "type": "string"
                    },
                    "filePath": {
                        "type": "string"
                    },
                    "content": {
                        "type": "string"
                    }
                },
                "required": ["fileName", "filePath", "content"]
                        }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "ListFiles",
            "description":""" List all the files and directory inside the given directory in the workspace.
                              Only provide a filename/directoryName or a path relative to the workspace root.
                              Never provide an absolute path.
                        """,
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string"
                    }
                },
                "required": ["filename"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "SearchFiles",
            "description":""" Searches for filepath that contains given file name in the workspace.
                              Only provide a filename relative to the workspace root.
                              Never provide an absolute path.
                        """,
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string"
                    }
                },
                "required": ["filename"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "ProjectTree",
            "description":""" Prints directories/files inside filename path in the workspace.
                              Only provide a filename relative to the workspace root.
                              Never provide an absolute path.
                        """,
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string"
                    }
                },
                "required": ["filename"]
            }
        }
    }
]