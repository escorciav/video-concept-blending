#!/bin/bash

# Create a directory to store the downloaded files (optional)
# If you want to download to the current directory, remove the next two lines.
# echo "Creating download directory 'davis'..."
# mkdir -p davis
# cd davis

# echo "Starting DAVIS dataset downloads..."

# # DAVIS 2016
# # echo "Downloading DAVIS 2016..."
# # wget https://graphics.ethz.ch/Downloads/Data/Davis/DAVIS-data.zip
# # if [ $? -ne 0 ]; then echo "Error downloading DAVIS 2016."; fi

# # DAVIS 2017 480p semi-supervised trainVal
# echo "Downloading DAVIS 2017 trainval 480p..."
# wget https://data.vision.ee.ethz.ch/csergi/share/davis/DAVIS-2017-trainval-480p.zip
# if [ $? -ne 0 ]; then echo "Error downloading DAVIS 2017 trainval 480p."; fi

# # DAVIS 2017 480p semi-supervised test-dev
# echo "Downloading DAVIS 2017 test-dev 480p..."
# wget https://data.vision.ee.ethz.ch/csergi/share/davis/DAVIS-2017-test-dev-480p.zip
# if [ $? -ne 0 ]; then echo "Error downloading DAVIS 2017 test-dev 480p."; fi

# # DAVIS 2017 480p semi-supervised test-challenge, relevant?
# # echo "Downloading DAVIS 2017 test-challenge 480p..."
# # wget https://data.vision.ee.ethz.ch/csergi/share/davis/DAVIS-2017-test-challenge-480p.zip
# # if [ $? -ne 0 ]; then echo "Error downloading DAVIS 2017 test-challenge 480p."; fi

# # DAVIS 2017 Object categories 480p
# echo "Downloading DAVIS 2017 semantics 480p..."
# wget https://data.vision.ee.ethz.ch/csergi/share/davis/DAVIS-2017_semantics-480p.zip
# if [ $? -ne 0 ]; then echo "Error downloading DAVIS 2017 semantics 480p."; fi

# # DAVIS 2017 scribbles
# echo "Downloading DAVIS 2017 scribbles trainval..."
# wget https://data.vision.ee.ethz.ch/csergi/share/DAVIS-Interactive/DAVIS-2017-scribbles-trainval.zip
# if [ $? -ne 0 ]; then echo "Error downloading DAVIS 2017 scribbles trainval."; fi

# echo "All download attempts finished."

echo "Unzipping archives into separate directories..."

# Ensure we are in the correct directory
# If running this standalone, navigate to davis_datasets first
# cd davis_datasets

for zip_file in $(ls *.zip); do
  # Get the base name of the zip file (without .zip extension)
  dir_name=$(basename "$zip_file" .zip)

  # Create a directory named after the zip file
  echo "Creating directory: $dir_name"
  mkdir -p "$dir_name"

  # Unzip the archive into the created directory, quietly (-q)
  # Use -o to overwrite files within the *same* archive if needed,
  # but it won't conflict between different archives as they are in separate dirs.
  echo "Unzipping $zip_file into $dir_name/ ..."
  unzip -oq "$zip_file" -d "$dir_name"
  if [ $? -ne 0 ]; then
    echo "Error unzipping $zip_file."
  else
    echo "Successfully unzipped $zip_file."
  fi
done

echo "Unzipping process finished."

# cd .. # Go back to the original directory
