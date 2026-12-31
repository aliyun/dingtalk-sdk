// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetResourceOverviewResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public List<GetResourceOverviewResponseBodyResult> Result { get; set; }
        public class GetResourceOverviewResponseBodyResult : TeaModel {
            [NameInMap("availableCount")]
            [Validation(Required=false)]
            public string AvailableCount { get; set; }

            [NameInMap("bizType")]
            [Validation(Required=false)]
            public string BizType { get; set; }

            [NameInMap("bizTypeName")]
            [Validation(Required=false)]
            public string BizTypeName { get; set; }

            [NameInMap("business")]
            [Validation(Required=false)]
            public string Business { get; set; }

            [NameInMap("freeType")]
            [Validation(Required=false)]
            public string FreeType { get; set; }

            [NameInMap("name")]
            [Validation(Required=false)]
            public string Name { get; set; }

            [NameInMap("resourceType")]
            [Validation(Required=false)]
            public string ResourceType { get; set; }

            [NameInMap("totalCount")]
            [Validation(Required=false)]
            public string TotalCount { get; set; }

            [NameInMap("totalFragment")]
            [Validation(Required=false)]
            public string TotalFragment { get; set; }

            [NameInMap("updateType")]
            [Validation(Required=false)]
            public string UpdateType { get; set; }

            [NameInMap("validCount")]
            [Validation(Required=false)]
            public string ValidCount { get; set; }

            [NameInMap("validFragment")]
            [Validation(Required=false)]
            public string ValidFragment { get; set; }

        }

    }

}
