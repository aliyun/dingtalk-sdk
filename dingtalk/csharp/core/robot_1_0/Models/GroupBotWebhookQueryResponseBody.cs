// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkrobot_1_0.Models
{
    public class GroupBotWebhookQueryResponseBody : TeaModel {
        [NameInMap("chatbotInstanceVOList")]
        [Validation(Required=false)]
        public List<GroupBotWebhookQueryResponseBodyChatbotInstanceVOList> ChatbotInstanceVOList { get; set; }
        public class GroupBotWebhookQueryResponseBodyChatbotInstanceVOList : TeaModel {
            [NameInMap("creatorUserId")]
            [Validation(Required=false)]
            public string CreatorUserId { get; set; }

            [NameInMap("downloadIconURL")]
            [Validation(Required=false)]
            public string DownloadIconURL { get; set; }

            [NameInMap("name")]
            [Validation(Required=false)]
            public string Name { get; set; }

            [NameInMap("openRobotType")]
            [Validation(Required=false)]
            public int? OpenRobotType { get; set; }

            [NameInMap("robotCode")]
            [Validation(Required=false)]
            public string RobotCode { get; set; }

            [NameInMap("webhook")]
            [Validation(Required=false)]
            public string Webhook { get; set; }

        }

    }

}
