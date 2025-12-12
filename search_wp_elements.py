import os

def search_in_files(base_path, keyword):
	allowed_extensions = (".php", ".html", ".htm", ".css", ".js")

	print("Searching for  '{keyword}' in: {base_path}\n")
	
	for root, dirs, files in os.walk(base_path):
		for filename in files:
			if filename.endswith(allowed_extensions):
				file_path = os.path.join(root, filename)
				
				try:
					with open(file_path, "r", encoding="utf-8") as file:
						for line_number, line in enumerate(file, start=1):
							if keyword in line:
								print(f"{file_path} (line {line_number}):")
								print(f" {line.strip()}")
								print("-" * 60)

				except UnicodeDecodeError:
					try:
						with open(file_path, "r", encoding="latin-1") as file:
							for line_number, line in enumerate(file, start=1):
								if keyword in line:
									print(f"{file_path} (line {line_number}):")
									print(f" {line.strip()}")
									print("-" * 60)

					except Exception as e:
						print(f"Could not read {file_path}: {e}")

				except Exception as e:
					print(f"Could not read {file_path}: {e}")


if __name__ == "__main__":
	print("==WordPress Element Finder===")
	wp_path = input("Enter WordPress folder path here: ").strip()
	keyword = input("Enter the id or classname to search: ").strip()

	search_in_files(wp_path, keyword)