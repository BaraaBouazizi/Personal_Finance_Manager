from exceptions import StorageError

class CSVStorage:
    @staticmethod
    def save(filename, data, fieldnames):
        try:
            with open(filename, 'w') as f:
                # write header
                f.write(",".join(fieldnames) + "\n")
                # write rows
                for row in data:
                    f.write(",".join(str(row[field]) for field in fieldnames) + "\n")
        except Exception as e:
            raise StorageError(f"Error saving file '{filename}': {e}")

        
    #so we don't create instance of the class
    @staticmethod
    
    def load(filename):
       
        try:
            with open(filename, "r") as f:
                lines = f.readlines()

            if not lines:
                return []
            fieldnames = lines[0].strip().split(",")

            data = []

            for line in lines[1:]:
                row_values = line.strip().split(",")
                row_dict = {}
                for i in range(len(fieldnames)):
                    row_dict[fieldnames[i]] = row_values[i]

                data.append(row_dict)

            return data

        except FileNotFoundError:
            return []

        except Exception as e:
            raise StorageError(f"Error loading file '{filename}': {e}")
