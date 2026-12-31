// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetMinuteHistoryListResponseBody : TeaModel {
        [NameInMap("list")]
        [Validation(Required=false)]
        public List<GetMinuteHistoryListResponseBodyList> List { get; set; }
        public class GetMinuteHistoryListResponseBodyList : TeaModel {
            [NameInMap("bizType")]
            [Validation(Required=false)]
            public int? BizType { get; set; }

            [NameInMap("clearReason")]
            [Validation(Required=false)]
            public string ClearReason { get; set; }

            [NameInMap("duration")]
            [Validation(Required=false)]
            public long? Duration { get; set; }

            [NameInMap("isCleared")]
            [Validation(Required=false)]
            public int? IsCleared { get; set; }

            [NameInMap("isRedirected")]
            [Validation(Required=false)]
            public bool? IsRedirected { get; set; }

            [NameInMap("latestBeginTime")]
            [Validation(Required=false)]
            public long? LatestBeginTime { get; set; }

            [NameInMap("scene")]
            [Validation(Required=false)]
            public string Scene { get; set; }

            [NameInMap("spaceSize")]
            [Validation(Required=false)]
            public long? SpaceSize { get; set; }

            [NameInMap("title")]
            [Validation(Required=false)]
            public string Title { get; set; }

            [NameInMap("unionId")]
            [Validation(Required=false)]
            public string UnionId { get; set; }

            [NameInMap("userName")]
            [Validation(Required=false)]
            public string UserName { get; set; }

            [NameInMap("userRole")]
            [Validation(Required=false)]
            public string UserRole { get; set; }

            [NameInMap("uuid")]
            [Validation(Required=false)]
            public string Uuid { get; set; }

        }

        [NameInMap("maxResults")]
        [Validation(Required=false)]
        public int? MaxResults { get; set; }

        [NameInMap("nextToken")]
        [Validation(Required=false)]
        public string NextToken { get; set; }

    }

}
