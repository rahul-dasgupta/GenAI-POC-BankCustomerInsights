import os

from azure.storage.blob import BlobServiceClient


def download_blob(blob_name):
    connection_string = os.environ["AZURE_STORAGE_CONNECTION_STRING"]
    container_name = "mygenaipoc"
    download_file_path = f"/Users/Rahul/Downloads/{blob_name}"

    blob_service_client = BlobServiceClient.from_connection_string(connection_string)
    container_client = blob_service_client.get_container_client(container_name)
    blob_client = container_client.get_blob_client(blob_name)

    with open(download_file_path, "wb") as download_file:
        download_file.write(blob_client.download_blob().readall())

    print(f"Downloaded {blob_name} to {download_file_path}")


# Example usage (uncomment to test directly)
# download_blob("OGS005065438202609.pdf")
