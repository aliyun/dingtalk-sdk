// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdoc_2_0.Models
{
    public class ListOrgOuterMembersResponseBody : TeaModel {
        [NameInMap("hasMore")]
        [Validation(Required=false)]
        public bool? HasMore { get; set; }

        [NameInMap("items")]
        [Validation(Required=false)]
        public List<ListOrgOuterMembersResponseBodyItems> Items { get; set; }
        public class ListOrgOuterMembersResponseBodyItems : TeaModel {
            [NameInMap("createdTime")]
            [Validation(Required=false)]
            public string CreatedTime { get; set; }

            [NameInMap("dentryUuid")]
            [Validation(Required=false)]
            public string DentryUuid { get; set; }

            [NameInMap("memberId")]
            [Validation(Required=false)]
            public string MemberId { get; set; }

            [NameInMap("memberName")]
            [Validation(Required=false)]
            public string MemberName { get; set; }

            [NameInMap("memberRoleId")]
            [Validation(Required=false)]
            public string MemberRoleId { get; set; }

            [NameInMap("memberType")]
            [Validation(Required=false)]
            public string MemberType { get; set; }

            [NameInMap("nodeName")]
            [Validation(Required=false)]
            public string NodeName { get; set; }

            [NameInMap("outsideCorpId")]
            [Validation(Required=false)]
            public string OutsideCorpId { get; set; }

            [NameInMap("updatedTime")]
            [Validation(Required=false)]
            public string UpdatedTime { get; set; }

        }

        [NameInMap("nextToken")]
        [Validation(Required=false)]
        public string NextToken { get; set; }

    }

}
