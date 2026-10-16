# SharePoint

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/sharepoint

The SharePoint group of actions allows the utilization of the SharePoint connector from within desktop flows, alleviating the need to create a cloud flow in order to use its actions. This connector is the same as the one used across Power Automate cloud flows, Power Apps, and Logic Apps. It uses the same parameters and returns the same type of data.

Ações: 2

## How to download the content of a SharePoint folder

> [!IMPORTANT] > Before replicating the following steps, ensure that you are familiar with lists, custom objects, loops, conditionals, and the percentage notation. 1. Ensure that you installed the latest version of Power Automate for desktop. 1. Create a new desktop flow. 1. If the identifier of the target folder is unknown, use the **Get folder metadata using path** SharePoint action to retrieve it. This action requires the folder's path and produces a custom object containing the folder's meta

## How to upload a local file to SharePoint

1. Ensure that you installed the latest version of Power Automate for desktop. 1. Create a new desktop flow. 1. Deploy the **Convert file to binary data** action and select the desired file on your local drive. The action stores the converted file in the **BinaryData** variable. :::image type="content" source="media\sharepoint\convert-file-binary-data-action.png" alt-text="Screenshot of the Convert file to binary data action."::: 1. Find the **SharePoint** group of actions in the flow designer a
