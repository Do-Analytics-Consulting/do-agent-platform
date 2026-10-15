# Microsoft Teams

Fonte: https://learn.microsoft.com/en-us/connectors/teams/

Ações: 109. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Add a member to a channel

Adds a member to a channel in Microsoft Teams. The channel must be a private or shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| User | userId | True | string | User principal name or Microsoft Entra ID to add |
| Set user as channel owner | owner |  | boolean | True, if the user should be a channel owner |

## Add a member to a team

Adds a member to a team in Microsoft Teams

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| User | userId | True | string | User principal name or Microsoft Entra ID to add |
| Set user as team owner | owner |  | boolean | True, if the user should be a team owner |

## Add a member to a team tag

Adds a user to a team tag

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Tag | tagId | True | string | Select tag |
| User's ID | userId | True | string | The user's ID of the member to add to the tag, must be in a format like '550e8400-e29b-41d4-a716-446655440000'. |

Retorna: Body AddMemberToTagResponseSchema

## Add a user to a chat

Adds a user to a chat in Microsoft Teams.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Conversation ID | chatId | True | string | The chat's unique identifier |
| User | userId | True | string | User principal name or Microsoft Entra ID to add |
| Set user as chat owner | owner |  | boolean | True, if the user should be a chat owner |
| Visible history start date time | visibleHistoryStartDateTime |  | date-time | Timestamp that represents how far back in the chat history the new member can see. If not specified, no history is shared. |

## Add an item to a section

Adds an item (chat, channel, meeting, or community) currently in a system-defined section to a user-defined teamwork section. Use Move Section Item to relocate items already in another user-defined section.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Section ID | sectionId | True | string | The section ID |
| ETag | If-Match | True | string | The value of the @microsoft.graph.sectionsVersion annotation returned when you list sections, or the @odata.etag value from any previously retrieved section. Required for optimistic concurrency contr… |
| Item ID | id | True | string | The conversation ID of the chat, channel, meeting, or community to add to the section. For community items, the service automatically normalizes the ID to the 19:{id}@EngageCommunity format. |

Retorna: An item (chat, channel, meeting, or community) within a teamwork section Body SectionItemResponse

## Archive a channel

Archive a channel in a team. When a channel is archived, users can't send new messages or react to existing messages in the channel, edit the channel settings, or make other changes to the channel. Archiving is an asynchronous operation.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Set SharePoint site to read-only for members | shouldSetSpoSiteReadOnlyForMembers |  | boolean | If true, sets permissions for channel members to read-only on the SharePoint Online site associated with the team. |

Retorna: Body AsyncOperationResponse

## Create a channel

Create a new channel within a specified team

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Description | description |  | string | Optional textual description for the channel |
| Name | displayName | True | string | Channel name as it appears in Microsoft Teams |
| Membership Type | membershipType |  | string | The type of channel. Private channels are accessible only to specific members. Shared channels can be shared with users outside the team. Defaults to standard. |

Retorna: Body CreateChannelResponse

## Create a chat

Creates a one on one or group chat

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Title | topic |  | string | Title, displayed only in group chats |
| Members to add | members | True | string | User's IDs, separated by semicolons |

Retorna: Response for new chat that was created Body NewChatResponse

## Create a section

Creates a new teamwork section for the current user

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| ETag | If-Match | True | string | The value of the @microsoft.graph.sectionsVersion annotation returned when you list sections, or the @odata.etag value from any previously retrieved section. Required for optimistic concurrency contr… |
| Display Name | displayName | True | string | The display name of the section |
| Icon Type | iconType |  | string | Type of icon. Emoji Unicode character. |
| Is Expanded | isExpanded |  | boolean | Whether the section is expanded |
| Sort Type | sortType |  | string | The sort type for the section |

Retorna: A teamwork section Body SectionResponse

## Create a tag for a team

Creates a tag in a team

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Display Name | displayName | True | string | The name of the tag as it appears to the user in Microsoft Teams. |
| Members' IDs | members | True | string | List of users' IDs separated by semi-colons, identifier must be in a format like '550e8400-e29b-41d4-a716-446655440000'. |

Retorna: The created tag for a team Tag CreateTagResponseSchema

## Create a team

Creates a new team in Microsoft Teams

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team Name | displayName | True | string | The name of the team |
| Description | description | True | string | An optional description for the team |
| Visibility | visibility |  | string | The visibility of the the team |

Retorna: Body CreateATeamResponse

## Create a Teams meeting

Create a meeting with a link at the bottom of the invite to join the meeting online on Microsoft Teams.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Calendar id | calendarid | True | string | Select a value |
| Subject | subject | True | string | The text of the event's subject line |
| Event message content | content | True | string | The content of the event |
| Time zone | timeZone | True | string | Time zone of the event |
| Start time | dateTime | True | date-no-tz | Start time of the event (example: '2017-08-29T04:00:00') |
| End time | dateTime | True | date-no-tz | End time of the event (example: '2017-08-29T05:00:00') |
| Required attendees | requiredAttendees |  | email | Required attendees for the event separated by semicolons |
| Optional attendees | optionalAttendees |  | email | Optional attendees for the event separated by semicolons |
| display name | displayName |  | string | The name associated with the location |
| Importance | importance |  | string | The importance of the event: low, normal or high |
| Recurrence pattern | type |  | string | Pattern for the recurrence. Required when meeting is a recurrence |
| Recurrence interval | interval |  | integer | The number of units between occurrences, where units can be in days, weeks, months, or years, depending on the type. Required when meeting is a recurrence |
| Days of week | daysOfWeek |  | array of string | Comma separated days of weeks (example: 'Monday,Wednesday,Friday') |
| Week Index | index |  | string | Specifies on which day of the week the event occurs. Default is first |
| Recurrence start date | startDate |  | date | Start date of the recurrence, format YYYY-MM-DD. Required when meeting is a recurrence |
| Recurrence end date | endDate |  | date | End date of the recurrence, format YYYY-MM-DD |
| All day event | isAllDay |  | boolean | Set to true if the event lasts all day |
| Pre-event reminder time | reminderMinutesBeforeStart |  | integer | The number of minutes before the event start time that the reminder alert occurs |
| Enable reminders | isReminderOn |  | boolean | Set to true if an alert is set to remind the user of the event |
| Status show as | showAs |  | string | Status to show during the event |
| Request response | responseRequested |  | boolean | Set to true if the sender would like a response when the event is accepted |

Retorna: Response for new meeting that was created Body NewMeetingRespone

## Delete a member from a team tag

Deletes a member from a team tag

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Tag | tagId | True | string | Select tag |
| Tag Member ID | tagMemberId | True | string | ID of the member to remove from the tag |

## Delete a section

Deletes a teamwork section for the current user

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Section ID | sectionId | True | string | The section ID |
| ETag | If-Match | True | string | The value of the @microsoft.graph.sectionsVersion annotation returned when you list sections, or the @odata.etag value from any previously retrieved section. Required for optimistic concurrency contr… |

## Delete a team tag

Deletes a tag from a team

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Tag | tagId | True | string | Select tag |

## Get a section

Gets a specific teamwork section by ID

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Section ID | sectionId | True | string | The section ID |

Retorna: A teamwork section Body SectionResponse

## Get a team

Gets the details for a team in Microsoft Teams.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |

Retorna: Get team response Body GetTeamResponse

## Get a team's profile picture

Gets the profile picture of a team in Microsoft Teams as an image file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |

Retorna: response file

## Get a team tag

Gets a specific tag by ID from a team

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Tag | tagId | True | string | Select tag |

Retorna: The created tag for a team Tag CreateTagResponseSchema

## Get AI insight

Gets a specific AI-generated insight for an online meeting. Requires Microsoft 365 Copilot license.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Meeting ID | meetingId | True | string | The online meeting ID |
| AI Insight ID | aiInsightId | True | string | The AI insight ID |

Retorna: A detailed AI-generated insight for an online meeting, including the meeting summary notes, action items, and participant mention events. Body AiInsightDetailResponse

## Get all ad-hoc call recordings

Gets all recordings from ad-hoc calls for the signed-in user

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Start Date Time | startDateTime |  | date-time | The start date and time to filter recordings |
| End Date Time | endDateTime |  | date-time | The end date and time to filter recordings |
| Top | $top |  | integer | The number of recordings to return |
| Skip Token | $skiptoken |  | string | The skip token for pagination |
| Delta Token | $deltatoken |  | string | The delta token for tracking changes |

Retorna: Body CallRecordingCollectionResponse

## Get all ad-hoc call transcripts

Gets all transcripts from ad-hoc calls for the signed-in user

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Start Date Time | startDateTime |  | date-time | The start date and time to filter transcripts |
| End Date Time | endDateTime |  | date-time | The end date and time to filter transcripts |
| Top | $top |  | integer | The number of transcripts to return |
| Skip Token | $skiptoken |  | string | The skip token for pagination |
| Delta Token | $deltatoken |  | string | The delta token for tracking changes |

Retorna: Body CallTranscriptCollectionResponse

## Get an @mention token for a team tag

Creates a token that can be inserted into a message or adaptive card sent as a user in a channel to @mention a team tag.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Tag | tagId | True | string | Select tag |

Retorna: @mention token for a tag Body AtMentionTagResponse

## Get an @mention token for a user

Creates a token that can be inserted into a message or adaptive card to @mention a user.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| User | userId | True | string | Specify a user principal or user ID to @mention |

Retorna: @mention Token Body AtMentionUser_V1

## Get an online meeting

Retrieves the properties and relationships of an online meeting. You can look up a meeting by meeting ID, join web URL, or join meeting ID.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Lookup by | lookupType | True | string | Select how to identify the meeting |
| Lookup value | lookupValue | True | string | The value corresponding to the selected lookup type (meeting ID, join web URL, or join meeting ID) |

Retorna: Body GetOnlineMeeting_Response

## Get call recording

Gets a specific recording for an ad-hoc call

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Call ID | callId | True | string | The call ID |
| Recording ID | recordingId | True | string | The recording ID |

Retorna: A call recording Body CallRecordingResponse

## Get call recording content

Gets the content of a call recording

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Call ID | callId | True | string | The call ID |
| Recording ID | recordingId | True | string | The recording ID |

Retorna: response file

## Get call transcript

Gets a specific transcript for an ad-hoc call

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Call ID | callId | True | string | The call ID |
| Transcript ID | transcriptId | True | string | The transcript ID |

Retorna: A call transcript Body CallTranscriptResponse

## Get call transcript content

Gets the content of a call transcript

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Call ID | callId | True | string | The call ID |
| Transcript ID | transcriptId | True | string | The transcript ID |

Retorna: response string

## Get details for a specific channel in a team

Get the channel details

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |

Retorna: Get team channel details response Body GetChannelResponse

## Get meeting recording

Gets a specific recording for an online meeting

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Meeting ID | meetingId | True | string | The online meeting ID |
| Recording ID | recordingId | True | string | The recording ID |

Retorna: A call recording Body CallRecordingResponse

## Get meeting recording content

Gets the content stream of a meeting recording

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Meeting ID | meetingId | True | string | The online meeting ID |
| Recording ID | recordingId | True | string | The recording ID |

Retorna: response file

## Get meeting transcript

Gets a specific transcript for an online meeting

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Meeting ID | meetingId | True | string | The online meeting ID |
| Transcript ID | transcriptId | True | string | The transcript ID |

Retorna: A call transcript Body CallTranscriptResponse

## Get meeting transcript content

Gets the content of a meeting transcript

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Meeting ID | meetingId | True | string | The online meeting ID |
| Transcript ID | transcriptId | True | string | The transcript ID |

Retorna: response string

## Get message details

Gets the details of a message in a chat or a channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Message | messageId | True | string | Message ID |
| Message type | threadType | True | string | Choose message type |
| Get message details request | body | True | dynamic | The get message details request |

Retorna: The outputs of this operation are dynamic.

## Get messages in a channel

Gets messages from a channel in a specific team. For shared channels, the team ID must refer to the host team, which is the team that owns the shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |

Retorna: Body GetMessagesFromConversation_Response

## Get messages in a chat

Retrieves messages from a one on one or group chat

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Conversation ID | chatId | True | string | The chat's unique identifier |
| Filter Query | $filter |  | string | An OData filter query to restrict the entries returned (e.g. membershipType eq 'standard'). |
| Order By | $orderby |  | string | An OData orderBy query option for specifying the order of entries (e.g., displayName asc). |
| Top | $top |  | string | An OData top query option for specifying the maximum number of entries returned. |

Retorna: Body GetMessagesFromConversation_Response

## Join a member to a channel

Joins a member to a channel they already have access to in Microsoft Teams. This expresses the member's interest in the channel's activity and conversations.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| User | userId | True | string | User principal name or Microsoft Entra ID of the member to join. They must already have access to the channel (for example, through team membership). |

## List AI insights

Lists AI-generated insights for an online meeting. Requires Microsoft 365 Copilot license.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Meeting ID | meetingId | True | string | The online meeting ID |

Retorna: Body AiInsightCollectionResponse

## List all channels

Lists all the channels for a specific team, including channels that are shared with the team

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Filter Query | $filter |  | string | An OData filter query to restrict the entries returned (e.g. membershipType eq 'standard'). |
| Order By | $orderby |  | string | An OData orderBy query option for specifying the order of entries (e.g., displayName asc). |

Retorna: `Channel List` (array of ChannelWithOwnerTeam…)

## List all tags for a team

Lists the team's tags

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |

Retorna: Body GetTagsResponseSchema

## List associated teams

Lists all the teams you are a direct member of, or are a member of a shared channel that is hosted inside the team.

Retorna: `Teams List` (array of AssociatedTeamInfo)

## List call recordings

Lists all recordings for an ad-hoc call

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Call ID | callId | True | string | The call ID |

Retorna: Body CallRecordingCollectionResponse

## List call transcripts

Lists all transcripts for an ad-hoc call

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Call ID | callId | True | string | The call ID |

Retorna: Body CallTranscriptCollectionResponse

## List channels

Lists all the channels for a specific team

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Filter Query | $filter |  | string | An OData filter query to restrict the entries returned (e.g. membershipType eq 'standard'). |
| Order By | $orderby |  | string | An OData orderBy query option for specifying the order of entries (e.g., displayName asc). |

Retorna: `Channel List` (array of GetChannelResponse)

## List chat or channel members

List direct members of a group chat or a channel

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Thread type | threadType | True | string | Choose message type |
| Filter Query | $filter |  | string | An OData filter query to restrict the entries returned (e.g. membershipType eq 'standard'). |
| List members request | body | True | dynamic | The list members request |

Retorna: List members response schema Body ListMembersResponseSchema

## List chats

Lists recent chats you are a part of

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Chat Types | chatType | True | string | Filter by type |
| Topic | topic | True | string | Filter by whether or not the topic name is defined |

Retorna: `Chats List` (array of object), `Topic` (string), `Created Date Time` (date-time), `Last Updated Date Time` (date-time), `Conversation ID` (string)

## List joined teams

Lists all the teams in Microsoft Teams that you are a member of

Retorna: `Teams List` (array of object), `Description` (string), `Name` (string), `ID` (string)

## List meeting recordings

Lists all recordings for an online meeting

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Meeting ID | meetingId | True | string | The online meeting ID |

Retorna: Body CallRecordingCollectionResponse

## List meeting transcripts

Lists all transcripts for an online meeting

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Meeting ID | meetingId | True | string | The online meeting ID |

Retorna: Body CallTranscriptCollectionResponse

## List owned teams

Lists all the teams in Microsoft Teams that you own.

Retorna: `Teams List` (array of object), `Description` (string), `Name` (string), `ID` (string)

## List replies of a channel message

List replies to a message in a channel in a specific team. For shared channels, the team ID must refer to the host team, which is the team that owns the shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Message | messageId | True | string | Message ID |
| Latest replies count | $top |  | integer | The number of latest replies to return. The default value is 20. The supported value is between 1 and 50. |

Retorna: List replies response schema Body ListRepliesResponseSchema

## List section items

Lists the items (chats, channels, meetings, communities) in a teamwork section. Each item belongs to exactly one section at a time.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Section ID | sectionId | True | string | The section ID |

Retorna: Body ListSectionItemsResponse

## List sections

Lists the current user's teamwork sections

Retorna: Body ListSectionsResponse

## List team members

Lists the members of a team in Microsoft Teams

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Filter Query | $filter |  | string | An OData filter query to restrict the entries returned (e.g. membershipType eq 'standard'). |
| Top | $top |  | string | An OData top query option for specifying the maximum number of entries returned. |

Retorna: List members response schema Body ListMembersResponseSchema

## List the members of a team tag

Lists the members of a team tag

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Tag | tagId | True | string | Select tag |

Retorna: Body GetTagMembersResponseSchema

## Move a section item

Atomically moves an item from one user-defined teamwork section to another user-defined section. Each item can belong to only one section at a time. This action removes the item from its current section and adds it to the target section.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Section ID | sectionId | True | string | The section ID |
| Section Item ID | sectionItemId | True | string | The section item ID (the conversation ID of the underlying chat, channel, meeting, or community) |
| ETag | If-Match | True | string | The value of the @microsoft.graph.sectionsVersion annotation returned when you list sections, or the @odata.etag value from any previously retrieved section. Required for optimistic concurrency contr… |
| Target Section ID | targetSectionId | True | string | The ID of the section to move the item to |

Retorna: An item (chat, channel, meeting, or community) within a teamwork section Body SectionItemResponse

## Post a choice of options as the Flow bot to a user

Send a set of options to a Microsoft Teams user, that they must respond to before the flow will continue. This action will pause the flow until the user response to the options

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| User message with options subscription request | UserMessageWithOptionsSubscriptionRequest | True | dynamic | The user message with options subscription request |

Retorna: The outputs of this operation are dynamic.

## Post a feed notification

Posts a notification to a user's activity feed linking to a chat or team.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post as | poster | True | string | Select an option |
| Notification type | notificationType | True | string | Choose notification type |
| Post feed notification request | body | True | dynamic | The post feed notification request |

## Post a message (V2) [DEPRECATED]

Post a message to a channel in a specific team. For shared channels, the team ID must refer to the host team, which is the team that owns the shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Subject | subject |  | string | Subject of the message. |
| Message | content | True | string | Body of the message. |
| Type | contentType | True | string | Content type: html or text. |

## Post a message (V3) [DEPRECATED]

Posts a message to a channel in a specific team. For shared channels, the team ID must refer to the host team, which is the team that owns the shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Subject | subject |  | string | Subject of the message. |
| Message | content | True | html | Body of the message. |

Retorna: Body MessageId

## Post a message [DEPRECATED]

Posts a message to a channel in a specific team. For shared channels, the team ID must refer to the host team, which is the team that owns the shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Message | content | True | html | Body of the message. |

## Post a message as the Flow bot to a channel [DEPRECATED]

Easily automate the process of posting a message to a Teams channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Post notification request | PostNotificationRequest | True | dynamic | The post notification request |

## Post a message as the Flow bot to a user [DEPRECATED]

Easily automate the process of sending a message to someone in Teams.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post notification request | PostNotificationRequest | True | dynamic | The post notification request |

## Post a message to myself

Sends a message to the signed-in user's own Notes chat in Microsoft Teams.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Content type | contentType |  | string | The type of the message content |
| Content | content | True | string | The text or HTML content of the message |

Retorna: A message in a channel, one on one chat, or group chat Message ChatMessage

## Post a reply to a message (V2) [DEPRECATED]

Posts a reply to a message in a channel in a specific team. For shared channels, the team ID must refer to the host team, which is the team that owns the shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Message | messageId | True | string | Message ID |
| Subject | subject |  | string | Subject of the message. |
| Reply | content | True | html | Body of the message. |

## Post a reply to a message [DEPRECATED]

Posts a reply to a message in a channel in a specific team. For shared channels, the team ID must refer to the host team, which is the team that owns the shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Message | messageId | True | string | Message ID |
| Subject | subject |  | string | Subject of the message. |
| Reply | content | True | string | Body of the message. |
| Type | contentType | True | string | Content type: html or text. |

## Post adaptive card and wait for a response

Posts an adaptive card to a chat or a channel and waits for a response from any user. This will pause the flow until any user responds.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post as | poster | True | string | Select an option |
| Post in | location | True | string | Select an option |
| Flow continuation subscription request | body | True | dynamic | The flow continuation subscription request |

Retorna: The outputs of this operation are dynamic.

## Post an Adaptive Card to a Teams channel and wait for a response [DEPRECATED]

Easily automate the process of sending a message to a Teams channel that contains actions to continue a waiting flow.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Update message | updateMessage |  | string | Message to be included in an update to the original card following response |
| Should update card | shouldUpdateCard |  | boolean | Whether or not to update the card following response |
| Channel | channelId | True | string | Add channel ID |
| Message | messageBody | True | string |  |

Retorna: The outputs of this operation are dynamic.

## Post an Adaptive Card to a Teams user and wait for a response [DEPRECATED]

Easily automate the process of sending a message to a Teams user that contains actions to continue a waiting flow.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Update message | updateMessage |  | string | Message to be included in an update to the original card following response |
| Should update card | shouldUpdateCard |  | boolean | Whether or not to update the card following response |
| Recipient | to | True | string | Add an email address |
| Summary | summary |  | string | The message summary |
| IsAlert | isAlert |  | boolean | If the message will be shown in the activity feed |
| Message | messageBody | True | string |  |

Retorna: The outputs of this operation are dynamic.

## Post card in a chat or channel

Posts a card to a chat or a channel

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post as | poster | True | string | Select an option |
| Post in | location | True | string | Select an option |
| Post card request | body | True | dynamic | The post card request |

Retorna: Body PostToConversationResponse

## Post message in a chat or channel

Posts a message to a chat or a channel

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post as | poster | True | string | Select an option |
| Post in | location | True | string | Select an option |
| Post message request | body | True | dynamic | The post message request |

Retorna: Body PostToConversationResponse

## Post your own adaptive card as the Flow bot to a channel [DEPRECATED]

Add the JSON card definition to create a custom post for a Teams channel. The post can contain images, graphs, text, and more.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Post adaptive card request | PostAdaptiveCardRequest | True | dynamic | The post adaptive card request |

Retorna: Body MessageId

## Post your own adaptive card as the Flow bot to a user [DEPRECATED]

Add the JSON card definition to create a custom message for a Teams user. The message can contain images, graphs, text, and more.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post adaptive card request | PostAdaptiveCardRequest | True | dynamic | The post adaptive card request |

Retorna: Body MessageId

## Remove a direct member from a channel

Removes a direct member from a channel in Microsoft Teams. The channel must be a private or shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Membership ID | membershipId | True | string | The membership ID of the direct member to remove from the channel. Use the 'List chat or channel members' action with thread type 'Channel' to look up the membership ID for a user. |

## Remove a member from a chat

Removes a member from a chat in Microsoft Teams. Only group chats support member removal.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Conversation ID | chatId | True | string | The chat's unique identifier |
| Membership ID | membershipId | True | string | The membership ID of the member to remove from the chat. Use the 'List chat or channel members' action with thread type 'Group chat' to look up the membership ID for a user. |

## Remove a member from a team

Removes a member from a team in Microsoft Teams

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Membership ID | membershipId | True | string | The membership ID of the member to remove from the team. Use the 'List team members' action to look up the membership ID for a user. |

## Remove an item from a section

Removes an item from a user-defined teamwork section. The underlying chat, channel, meeting, or community is not deleted; the item returns to its default system-defined section.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Section ID | sectionId | True | string | The section ID |
| Section Item ID | sectionItemId | True | string | The section item ID (the conversation ID of the underlying chat, channel, meeting, or community) |
| ETag | If-Match | True | string | The value of the @microsoft.graph.sectionsVersion annotation returned when you list sections, or the @odata.etag value from any previously retrieved section. Required for optimistic concurrency contr… |

## Reply with a message in a channel

Replies with a message to a channel's message

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post as | poster | True | string | Select an option |
| Post in | location | True | string | Select an option |
| Reply message request | body | True | dynamic | The reply message request |

Retorna: Body PostToConversationResponse

## Reply with an adaptive card in a channel

Replies with an adaptive card to a channel's message

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post as | poster | True | string | Select an option |
| Post in | location | True | string | Select an option |
| Reply adaptive card request | body | True | dynamic | The reply adaptive card request |

Retorna: Body PostToConversationResponse

## Send a Microsoft Graph HTTP request

Construct a Microsoft Graph REST API request to invoke against the Microsoft Teams endpoints. These segments are supported: 1st segment: /teams, /me, /users 2nd segment: channels, chats, installedApps, messages, pinnedMessages, onlineMeetings. Learn more: https://docs.microsoft.com/en-us/graph/use-the-api

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| URI | Uri | True | string | The full or relative URI. Example: https://graph.microsoft.com/{version}/{resource} |
| Method | Method | True | string | The HTTP method (default is GET) |
| Body | Body |  | binary | The request body content |
| Content-Type | ContentType |  | string | The content-type header for the body (default is application/json) |
| CustomHeader1 | CustomHeader1 |  | string | Custom header 1. Specify in format: header-name: header-value |
| CustomHeader2 | CustomHeader2 |  | string | Custom header 2. Specify in format: header-name: header-value |
| CustomHeader3 | CustomHeader3 |  | string | Custom header 3. Specify in format: header-name: header-value |
| CustomHeader4 | CustomHeader4 |  | string | Custom header 4. Specify in format: header-name: header-value |
| CustomHeader5 | CustomHeader5 |  | string | Custom header 5. Specify in format: header-name: header-value |

Retorna: response ObjectWithoutType

## Shifts: Approve a Swap Shifts request [DEPRECATED]

This action has been deprecated. Please use Approve a Swap Shifts request instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Swap Shifts Change Request ID | swapShiftsChangeRequestId | True | string | The unique ID of the request |
| Message From Recipient/Manager | message |  | string | A message when a request is accepted. |

## Shifts: Approve a Time Off request [DEPRECATED]

This action has been deprecated. Please use Approve a Time Off request instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Time Off Request ID | timeOffRequestId | True | string | The unique ID of the time off request |
| Message From Manager | message |  | string | A message from the manager to the sender/recipient when a request is accepted. |

## Shifts: Approve an Offer Shift request [DEPRECATED]

This action has been deprecated. Please use Approve an Offer Shift request instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Offer Shift Request ID | offerShiftRequestId | True | string | The unique ID of the offer shift request |
| Message From Recipient/Manager | message |  | string | A message when a request is accepted. |

## Shifts: Approve an Open Shift request [DEPRECATED]

This action has been deprecated. Please use Approve an Open Shift request instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Open Shift Change Request ID | openShiftChangeRequestId | True | string | The unique ID of the request |
| Message From Manager | message |  | string | A message from the manager to the sender/recipient when a request is accepted. |

## Shifts: Create a new Open Shift [DEPRECATED]

This action has been deprecated. Please use Create a new Open Shift instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Scheduling Group ID | schedulingGroupId |  | string | Scheduling Group ID |
| Display Name | displayName |  | string | Display Name |
| Notes | notes |  | string | Notes |
| From Start Time | startDateTime | True | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| To End Time | endDateTime | True | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| Theme | theme |  | string | Theme |
| Open Slot Count | openSlotCount | True | integer | Open Slot Count |
| Is Paid | isPaid |  | boolean | Is Paid |
| From Start Time | startDateTime | True | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| To End Time | endDateTime | True | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| Code | code |  | string | Code |
| Display Name | displayName |  | string | Display Name |

Retorna: Open Shift Entity Open Shift OpenShiftResponse

## Shifts: Decline a Swap Shifts request [DEPRECATED]

This action has been deprecated. Please use Decline a Swap Shifts request instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Swap Shifts Change Request ID | swapShiftsChangeRequestId | True | string | The unique ID of the request |
| Message From Recipient/Manager | message |  | string | A message when a request is declined. |

## Shifts: Decline a Time Off request [DEPRECATED]

This action has been deprecated. Please use Decline a Time Off request instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Time Off Request ID | timeOffRequestId | True | string | The unique ID of the time off request |
| Message From Manager | message |  | string | A message from the manager to the sender/recipient when a request is declined. |

## Shifts: Decline an Offer Shift request [DEPRECATED]

This action has been deprecated. Please use Decline an Offer Shift request instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Offer Shift Request ID | offerShiftRequestId | True | string | The unique ID of the offer shift request |
| Message From Recipient/Manager | message |  | string | A message when a request is declined. |

## Shifts: Decline an Open Shift request [DEPRECATED]

This action has been deprecated. Please use Decline an Open Shift request instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Open Shift Change Request ID | openShiftChangeRequestId | True | string | The unique ID of the request |
| Message From Manager | message |  | string | A message from the manager to the sender/recipient when a request is declined. |

## Shifts: Delete a shift [DEPRECATED]

This action has been deprecated. Please use Delete a Shift instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Shift ID | shiftId | True | string | The unique ID of the shift. |

## Shifts: Delete an open shift [DEPRECATED]

This action has been deprecated. Please use Delete an Open Shift instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Open Shift ID | openShiftId | True | string | The unique ID of the open shift. |

## Shifts: Get a schedule's details [DEPRECATED]

This action has been deprecated. Please use Get a Schedule's details instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |

Retorna: Schedule Entity Body ScheduleResponse

## Shifts: Get a scheduling group [DEPRECATED]

This action has been deprecated. Please use Get a Scheduling Group instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Scheduling Group ID | schedulingGroupId | True | string | The unique ID of the Scheduling Group. |

Retorna: Scheduling Group Entity Scheduling Group SchedulingGroupResponse

## Shifts: Get a shift [DEPRECATED]

This action has been deprecated. Please use Get a Shift instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Shift ID | shiftId | True | string | The unique ID of the shift. |

Retorna: Shift Entity Shift ShiftResponse

## Shifts: Get an open shift [DEPRECATED]

This action has been deprecated. Please use Get an Open Shift instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Open Shift ID | openShiftId | True | string | The unique ID of the open shift. |

Retorna: Open Shift Entity Open Shift OpenShiftResponse

## Shifts: List all Offer Shift requests [DEPRECATED]

This action has been deprecated. Please use List all Offer Shift requests in a team instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Top Count | $top |  | integer | Total number of requests to retrieve |
| Request State | state |  | string | Request state filter |

Retorna: `Offer Shift Requests List` (array of OfferShiftRequestRes…)

## Shifts: List all Open Shift requests [DEPRECATED]

This action has been deprecated. Please use List all Open Shift requests in a team instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Top Count | $top |  | integer | Total number of requests to retrieve |
| Request State | state |  | string | Request state filter |

Retorna: `Open Shift Change Requests List` (array of OpenShiftChangeReque…)

## Shifts: List all Open Shifts [DEPRECATED]

This action has been deprecated. Please use List all Open Shifts in a team instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| From Start Time | startTime |  | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| To End Time | endTime |  | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| Top Count | $top |  | integer | Total number of open shifts to retrieve |

Retorna: `Open Shifts List` (array of OpenShiftResponse)

## Shifts: List all scheduling groups [DEPRECATED]

This action has been deprecated. Please use List all Scheduling Groups in a team instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Top Count | $top |  | integer | Total number of entries to retrieve |

Retorna: `Scheduling Groups List` (array of SchedulingGroupRespo…)

## Shifts: List all shifts [DEPRECATED]

This action has been deprecated. Please use List all Shifts in a team instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| From Start Time | startTime |  | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| To End Time | endTime |  | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| Top Count | $top |  | integer | Total number of shifts to retrieve |

Retorna: `Shifts List` (array of ShiftResponse)

## Shifts: List all Swap Shifts requests [DEPRECATED]

This action has been deprecated. Please use List all Swap Shifts requests in a team instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Top Count | $top |  | integer | Total number of requests to retrieve |
| Request State | state |  | string | Request state filter |

Retorna: `Swap Shifts Change Requests List` (array of SwapShiftsChangeRequ…)

## Shifts: List all Time Off reasons [DEPRECATED]

This action has been deprecated. Please use List all Time Off Reasons in a team instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Top Count | $top |  | integer | Total number of Time Off reasons to retrieve |

Retorna: The list of Time Off Reasons. List of time off reasons associated with a team GetTimeOffReasonsResponse

## Shifts: List all Time Off requests [DEPRECATED]

This action has been deprecated. Please use List all Time Off requests in a team instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Top Count | $top |  | integer | Total number of requests to retrieve |
| Request State | state |  | string | Request state filter |

Retorna: `TimeOff Requests List` (array of TimeOffRequestRespon…)

## Shifts: Update an Open Shift [DEPRECATED]

This action has been deprecated. Please use Update an Open Shift instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | teamId | True | string | Select team |
| Open Shift ID | openShiftId | True | string | The unique ID of the open shift. |
| Scheduling Group ID | schedulingGroupId |  | string | Scheduling Group ID |
| Display Name | displayName |  | string | Display Name |
| Notes | notes |  | string | Notes |
| From Start Time | startDateTime | True | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| To End Time | endDateTime | True | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| Theme | theme |  | string | Theme |
| Open Slot Count | openSlotCount | True | integer | Open Slot Count |
| Is Paid | isPaid |  | boolean | Is Paid |
| From Start Time | startDateTime | True | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| To End Time | endDateTime | True | date-time | yyyy-MM-ddTHH:mm:ss.fffZ (UTC format) |
| Code | code |  | string | Code |
| Display Name | displayName |  | string | Display Name |

Retorna: Open Shift Entity Open Shift OpenShiftResponse

## Update a section

Updates a teamwork section for the current user

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Section ID | sectionId | True | string | The section ID |
| ETag | If-Match | True | string | The value of the @microsoft.graph.sectionsVersion annotation returned when you list sections, or the @odata.etag value from any previously retrieved section. Required for optimistic concurrency contr… |
| Display Name | displayName |  | string | The display name of the section |
| Icon Type | iconType |  | string | Type of icon. Emoji Unicode character. |
| Is Expanded | isExpanded |  | boolean | Whether the section is expanded |
| Sort Type | sortType |  | string | The sort type for the section |

Retorna: A teamwork section Body SectionResponse

## Update a team tag

Updates the display name of a tag in a team

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Tag | tagId | True | string | Select tag |
| Display Name | displayName | True | string | The new name of the tag as it appears to the user in Microsoft Teams. |

Retorna: The created tag for a team Tag CreateTagResponseSchema

## Update an adaptive card in a chat or channel

Updates an existing adaptive card

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Post as | poster | True | string | Select an option |
| Post in | location | True | string | Select an option |
| Update adaptive card request | body | True | dynamic | The update adaptive card request |

Retorna: Body PostToConversationResponse

## Update channel

Updates the properties of a channel in a specific team. Only the properties you provide are changed; omitted properties are left unchanged. For shared channels, the team ID must refer to the host team, which is the team that owns the shared channel.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Team | groupId | True | string | Select team |
| Channel | channelId | True | string | Channel ID |
| Display name | displayName |  | string | The new display name for the channel. |
| Description | description |  | string | The new description for the channel. |
