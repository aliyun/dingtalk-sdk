// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkminutes_1_0.Models
{
    public class ListMinutesCollaboratorsResponseBody : TeaModel {
        [NameInMap("groups")]
        [Validation(Required=false)]
        public List<ListMinutesCollaboratorsResponseBodyGroups> Groups { get; set; }
        public class ListMinutesCollaboratorsResponseBodyGroups : TeaModel {
            [NameInMap("members")]
            [Validation(Required=false)]
            public List<ListMinutesCollaboratorsResponseBodyGroupsMembers> Members { get; set; }
            public class ListMinutesCollaboratorsResponseBodyGroupsMembers : TeaModel {
                [NameInMap("memberType")]
                [Validation(Required=false)]
                public string MemberType { get; set; }

                [NameInMap("name")]
                [Validation(Required=false)]
                public string Name { get; set; }

                [NameInMap("openConversationId")]
                [Validation(Required=false)]
                public string OpenConversationId { get; set; }

                [NameInMap("roleSubResourceIds")]
                [Validation(Required=false)]
                public List<string> RoleSubResourceIds { get; set; }

                [NameInMap("roleType")]
                [Validation(Required=false)]
                public string RoleType { get; set; }

                [NameInMap("unionId")]
                [Validation(Required=false)]
                public string UnionId { get; set; }

            }

            [NameInMap("title")]
            [Validation(Required=false)]
            public string Title { get; set; }

        }

        [NameInMap("shareScopeConfig")]
        [Validation(Required=false)]
        public ListMinutesCollaboratorsResponseBodyShareScopeConfig ShareScopeConfig { get; set; }
        public class ListMinutesCollaboratorsResponseBodyShareScopeConfig : TeaModel {
            [NameInMap("roleCode")]
            [Validation(Required=false)]
            public string RoleCode { get; set; }

            [NameInMap("roleSubResourceIds")]
            [Validation(Required=false)]
            public List<string> RoleSubResourceIds { get; set; }

            [NameInMap("shareScope")]
            [Validation(Required=false)]
            public int? ShareScope { get; set; }

        }

        [NameInMap("shareScopeVersion")]
        [Validation(Required=false)]
        public int? ShareScopeVersion { get; set; }

    }

}
