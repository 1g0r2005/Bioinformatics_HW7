import re

input_file = "protein.faa"
output_file = "reformatted_protein.faa"

with open(input_file,"r") as f_in:
    with open(output_file, "w") as f_out:
        for line in f_in:
            if line.startswith(">"): #name
                name = line.split()[0][1:]
                organism = re.search(r'\[organism=([^\]]+)\]', line)
                if organism:
                    organism = organism.group(1).replace(" ", "_")
               
                    new_header = f">{organism}_{name}\n"
                    f_out.write(new_header)
            else:
                f_out.write(line)
