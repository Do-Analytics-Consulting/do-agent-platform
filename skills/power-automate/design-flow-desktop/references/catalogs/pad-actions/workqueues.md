# Work queues actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/workqueues

Work Queues in Power Automate can be used to store process-relevant data and provide a way to decouple complex processes and automations, allowing them to communicate asynchronously. Work queues can play a crucial role in improving the efficiency, scalability, and resiliency of automations and help prioritize work. Work queues allow you to complete highest-priority items first, regardless of whether they're processed by digital workers, human workers, or through integrations. > [!NOTE] > > - Production-level support for the first set of work queue-related actions requires Power Automate deskto

Ações: 7

## Process work queue items

The **Process work queue items** action indicates to the queue orchestrator that the machine is ready to process one or more work queue items. The user context requesting a new item needs to have sufficient privileges on the work queue and work queue items table in order to process work queues. :::image type="content" source="media\workqueues\work-queue-pad-procwqiaction-new.png" alt-text="Screenshot of the Process Work Queue Item action." lightbox="media\workqueues\work-queue-pad-procwqiaction-

## Update work queue item

The **Update work queue item** action allows users to change the status and processing results of the selected work queue item. :::image type="content" source="media\workqueues\UpdateWorkQueueItem.png" alt-text="Screenshot of the Update Work Queue Item action." lightbox="media\workqueues\UpdateWorkQueueItem.png":::

## Add work queue item

The **Add work queue item** action allows users to populate work queue items into a work queue, which has been set up in the flow portal. :::image type="content" source="media\workqueues\AddWorkQueueItem.png" alt-text="Screenshot of the add work queue item action." lightbox="media\workqueues\AddWorkQueueItem.png":::

## Add multiple work queue items

The **Add multiple work queue items** action allows users to add one or more work queue items to a work queue based on the data provided as work queue item data table. :::image type="content" source="media\workqueues\AddMultipleWorkQueueItems.png" alt-text="Screenshot of the add multiple work queue items action." lightbox="media\workqueues\AddMultipleWorkQueueItems.png"::: This action requires a custom data table that holds one or more work queue items. The data table must have eight columns and

## Requeue item with delay

The **Requeue item with delay** action allows users to readd a queue item being processed in the desktop flow, back into its originating queue. In addition, the queued item can be held and released until a defined time. :::image type="content" source="media\workqueues\RequeueWorkQueueItemWithDelay.png" alt-text="Screenshot of the requeue work queue item action." lightbox="media\workqueues\RequeueWorkQueueItemWithDelay.png":::

## Update work queue item processing notes

The **Update work queue item processing notes** action allows users to update or clear processing notes of the selected work queue item without changing its state or any other property. :::image type="content" source="media\workqueues\UpdateWorkQueueItemProcessingNotes.png" alt-text="Screenshot of the Update Work Queue Item Processing Notes action." lightbox="media\workqueues\UpdateWorkQueueItemProcessingNotes.png":::

## Get work queue items by filter

The **Get work queue items by filter** action allows users to retrieve one or more work queue items based on a FetchXML filter expression. :::image type="content" source="media\workqueues\GetWorkQueueItemsByFilter.png" alt-text="Screenshot of the Get work queue items by filter action." lightbox="media\workqueues\GetWorkQueueItemsByFilter.png":::
