// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class BatchGetCustomReportLinesResponseBody : TeaModel {
        [NameInMap("data")]
        [Validation(Required=false)]
        public List<BatchGetCustomReportLinesResponseBodyData> Data { get; set; }
        public class BatchGetCustomReportLinesResponseBodyData : TeaModel {
            [NameInMap("errorCode")]
            [Validation(Required=false)]
            public string ErrorCode { get; set; }

            [NameInMap("errorMsg")]
            [Validation(Required=false)]
            public string ErrorMsg { get; set; }

            [NameInMap("managerStaffId")]
            [Validation(Required=false)]
            public string ManagerStaffId { get; set; }

            [NameInMap("managerStaffIds")]
            [Validation(Required=false)]
            public List<string> ManagerStaffIds { get; set; }

            [NameInMap("staffId")]
            [Validation(Required=false)]
            public string StaffId { get; set; }

            [NameInMap("success")]
            [Validation(Required=false)]
            public bool? Success { get; set; }

        }

        [NameInMap("result")]
        [Validation(Required=false)]
        public bool? Result { get; set; }

    }

}
