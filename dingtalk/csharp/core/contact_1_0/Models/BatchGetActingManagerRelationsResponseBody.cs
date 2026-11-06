// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class BatchGetActingManagerRelationsResponseBody : TeaModel {
        [NameInMap("data")]
        [Validation(Required=false)]
        public List<BatchGetActingManagerRelationsResponseBodyData> Data { get; set; }
        public class BatchGetActingManagerRelationsResponseBodyData : TeaModel {
            [NameInMap("errorCode")]
            [Validation(Required=false)]
            public string ErrorCode { get; set; }

            [NameInMap("errorMsg")]
            [Validation(Required=false)]
            public string ErrorMsg { get; set; }

            [NameInMap("relations")]
            [Validation(Required=false)]
            public List<BatchGetActingManagerRelationsResponseBodyDataRelations> Relations { get; set; }
            public class BatchGetActingManagerRelationsResponseBodyDataRelations : TeaModel {
                [NameInMap("fromStaffId")]
                [Validation(Required=false)]
                public string FromStaffId { get; set; }

                [NameInMap("vOrgs")]
                [Validation(Required=false)]
                public List<BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs> VOrgs { get; set; }
                public class BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs : TeaModel {
                    [NameInMap("fullChain")]
                    [Validation(Required=false)]
                    public bool? FullChain { get; set; }

                    [NameInMap("fullDeptName")]
                    [Validation(Required=false)]
                    public string FullDeptName { get; set; }

                    [NameInMap("managerStaffIds")]
                    [Validation(Required=false)]
                    public List<string> ManagerStaffIds { get; set; }

                    [NameInMap("vOrgNo")]
                    [Validation(Required=false)]
                    public string VOrgNo { get; set; }

                    [NameInMap("visibleConfig")]
                    [Validation(Required=false)]
                    public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig VisibleConfig { get; set; }
                    public class BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig : TeaModel {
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

            }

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
