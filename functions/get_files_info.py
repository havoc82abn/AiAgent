def get_files_info(working_directory: str, directory: str = ".") -> str:
   target_dir =  os.path.normpath(ospath.join(os.path.abspath(working_directory), directory))
