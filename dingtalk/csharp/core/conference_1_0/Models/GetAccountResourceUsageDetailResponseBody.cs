// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetAccountResourceUsageDetailResponseBody : TeaModel {
        [NameInMap("list")]
        [Validation(Required=false)]
        public List<GetAccountResourceUsageDetailResponseBodyList> List { get; set; }
        public class GetAccountResourceUsageDetailResponseBodyList : TeaModel {
            [NameInMap("bizType")]
            [Validation(Required=false)]
            public string BizType { get; set; }

            [NameInMap("jobNumber")]
            [Validation(Required=false)]
            public string JobNumber { get; set; }

            [NameInMap("scene")]
            [Validation(Required=false)]
            public string Scene { get; set; }

            [NameInMap("sceneCode")]
            [Validation(Required=false)]
            public string SceneCode { get; set; }

            [NameInMap("startTime")]
            [Validation(Required=false)]
            public byte[] StartTime { get; set; }

            [NameInMap("taskUuid")]
            [Validation(Required=false)]
            public string TaskUuid { get; set; }

            [NameInMap("title")]
            [Validation(Required=false)]
            public string Title { get; set; }

            [NameInMap("unionId")]
            [Validation(Required=false)]
            public string UnionId { get; set; }

            [NameInMap("used")]
            [Validation(Required=false)]
            public int? Used { get; set; }

            [NameInMap("userDept")]
            [Validation(Required=false)]
            public string UserDept { get; set; }

            [NameInMap("userName")]
            [Validation(Required=false)]
            public string UserName { get; set; }

        }

        [NameInMap("maxResults")]
        [Validation(Required=false)]
        public int? MaxResults { get; set; }

        [NameInMap("nextToken")]
        [Validation(Required=false)]
        public string NextToken { get; set; }

        [NameInMap("totalUsed")]
        [Validation(Required=false)]
        public long? TotalUsed { get; set; }

    }

}
