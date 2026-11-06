// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class BatchSetVOrgVisibleConfigsResponseBody : TeaModel {
        [NameInMap("data")]
        [Validation(Required=false)]
        public List<BatchSetVOrgVisibleConfigsResponseBodyData> Data { get; set; }
        public class BatchSetVOrgVisibleConfigsResponseBodyData : TeaModel {
            [NameInMap("errorCode")]
            [Validation(Required=false)]
            public string ErrorCode { get; set; }

            [NameInMap("errorMsg")]
            [Validation(Required=false)]
            public string ErrorMsg { get; set; }

            [NameInMap("fromStaffId")]
            [Validation(Required=false)]
            public string FromStaffId { get; set; }

            [NameInMap("staffId")]
            [Validation(Required=false)]
            public string StaffId { get; set; }

            [NameInMap("success")]
            [Validation(Required=false)]
            public bool? Success { get; set; }

            [NameInMap("vOrgNo")]
            [Validation(Required=false)]
            public string VOrgNo { get; set; }

        }

        [NameInMap("result")]
        [Validation(Required=false)]
        public bool? Result { get; set; }

    }

}
