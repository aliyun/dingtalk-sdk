// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetAccountLicenceResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public List<GetAccountLicenceResponseBodyResult> Result { get; set; }
        public class GetAccountLicenceResponseBodyResult : TeaModel {
            [NameInMap("bizSubType")]
            [Validation(Required=false)]
            public string BizSubType { get; set; }

            [NameInMap("bizType")]
            [Validation(Required=false)]
            public string BizType { get; set; }

            [NameInMap("business")]
            [Validation(Required=false)]
            public string Business { get; set; }

            [NameInMap("endTime")]
            [Validation(Required=false)]
            public string EndTime { get; set; }

            [NameInMap("instanceId")]
            [Validation(Required=false)]
            public long? InstanceId { get; set; }

            [NameInMap("licenceName")]
            [Validation(Required=false)]
            public string LicenceName { get; set; }

            [NameInMap("licenceType")]
            [Validation(Required=false)]
            public int? LicenceType { get; set; }

            [NameInMap("orderCount")]
            [Validation(Required=false)]
            public int? OrderCount { get; set; }

            [NameInMap("startTime")]
            [Validation(Required=false)]
            public string StartTime { get; set; }

        }

    }

}
