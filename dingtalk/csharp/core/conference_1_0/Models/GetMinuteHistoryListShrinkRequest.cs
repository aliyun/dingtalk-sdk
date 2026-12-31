// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetMinuteHistoryListShrinkRequest : TeaModel {
        [NameInMap("bizTypes")]
        [Validation(Required=false)]
        public string BizTypesShrink { get; set; }

        [NameInMap("endTime")]
        [Validation(Required=false)]
        public long? EndTime { get; set; }

        [NameInMap("maxResults")]
        [Validation(Required=false)]
        public int? MaxResults { get; set; }

        [NameInMap("nextToken")]
        [Validation(Required=false)]
        public string NextToken { get; set; }

        [NameInMap("order")]
        [Validation(Required=false)]
        public int? Order { get; set; }

        [NameInMap("scene")]
        [Validation(Required=false)]
        public string Scene { get; set; }

        [NameInMap("startTime")]
        [Validation(Required=false)]
        public long? StartTime { get; set; }

        [NameInMap("transcribeStatus")]
        [Validation(Required=false)]
        public int? TranscribeStatus { get; set; }

        [NameInMap("unionIds")]
        [Validation(Required=false)]
        public string UnionIdsShrink { get; set; }

    }

}
