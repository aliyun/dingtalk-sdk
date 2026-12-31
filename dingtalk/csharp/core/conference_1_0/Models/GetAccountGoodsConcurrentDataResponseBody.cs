// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetAccountGoodsConcurrentDataResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public List<GetAccountGoodsConcurrentDataResponseBodyResult> Result { get; set; }
        public class GetAccountGoodsConcurrentDataResponseBodyResult : TeaModel {
            [NameInMap("confTime")]
            [Validation(Required=false)]
            public string ConfTime { get; set; }

            [NameInMap("maxCount")]
            [Validation(Required=false)]
            public string MaxCount { get; set; }

            [NameInMap("statDate")]
            [Validation(Required=false)]
            public string StatDate { get; set; }

            [NameInMap("statTag")]
            [Validation(Required=false)]
            public string StatTag { get; set; }

            [NameInMap("statType")]
            [Validation(Required=false)]
            public string StatType { get; set; }

        }

    }

}
