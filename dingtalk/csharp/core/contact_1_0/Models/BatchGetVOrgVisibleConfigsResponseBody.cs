// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class BatchGetVOrgVisibleConfigsResponseBody : TeaModel {
        [NameInMap("data")]
        [Validation(Required=false)]
        public List<BatchGetVOrgVisibleConfigsResponseBodyData> Data { get; set; }
        public class BatchGetVOrgVisibleConfigsResponseBodyData : TeaModel {
            [NameInMap("configs")]
            [Validation(Required=false)]
            public List<BatchGetVOrgVisibleConfigsResponseBodyDataConfigs> Configs { get; set; }
            public class BatchGetVOrgVisibleConfigsResponseBodyDataConfigs : TeaModel {
                [NameInMap("fromStaffId")]
                [Validation(Required=false)]
                public string FromStaffId { get; set; }

                [NameInMap("vOrgNo")]
                [Validation(Required=false)]
                public string VOrgNo { get; set; }

                [NameInMap("visibleConfig")]
                [Validation(Required=false)]
                public BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig VisibleConfig { get; set; }
                public class BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig : TeaModel {
                    [NameInMap("allowDeptIds")]
                    [Validation(Required=false)]
                    public List<long?> AllowDeptIds { get; set; }

                    [NameInMap("allowStaffIds")]
                    [Validation(Required=false)]
                    public List<string> AllowStaffIds { get; set; }

                    [NameInMap("selfVisible")]
                    [Validation(Required=false)]
                    public bool? SelfVisible { get; set; }

                }

            }

            [NameInMap("errorCode")]
            [Validation(Required=false)]
            public string ErrorCode { get; set; }

            [NameInMap("errorMsg")]
            [Validation(Required=false)]
            public string ErrorMsg { get; set; }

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
