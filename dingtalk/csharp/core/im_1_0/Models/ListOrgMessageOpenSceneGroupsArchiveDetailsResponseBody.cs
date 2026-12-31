// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkim_1_0.Models
{
    public class ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBody : TeaModel {
        [NameInMap("groupList")]
        [Validation(Required=false)]
        public List<ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList> GroupList { get; set; }
        public class ListOrgMessageOpenSceneGroupsArchiveDetailsResponseBodyGroupList : TeaModel {
            [NameInMap("archiveOpenTime")]
            [Validation(Required=false)]
            public long? ArchiveOpenTime { get; set; }

            [NameInMap("createTime")]
            [Validation(Required=false)]
            public long? CreateTime { get; set; }

            [NameInMap("groupType")]
            [Validation(Required=false)]
            public string GroupType { get; set; }

            [NameInMap("openConversationId")]
            [Validation(Required=false)]
            public string OpenConversationId { get; set; }

            [NameInMap("ownerUserId")]
            [Validation(Required=false)]
            public string OwnerUserId { get; set; }

            [NameInMap("title")]
            [Validation(Required=false)]
            public string Title { get; set; }

        }

        [NameInMap("hasMore")]
        [Validation(Required=false)]
        public bool? HasMore { get; set; }

        [NameInMap("nextToken")]
        [Validation(Required=false)]
        public string NextToken { get; set; }

        [NameInMap("success")]
        [Validation(Required=false)]
        public bool? Success { get; set; }

    }

}
