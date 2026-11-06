// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class BatchAddActingManagerRelationsRequest : TeaModel {
        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("items")]
        [Validation(Required=false)]
        public List<BatchAddActingManagerRelationsRequestItems> Items { get; set; }
        public class BatchAddActingManagerRelationsRequestItems : TeaModel {
            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("fromStaffId")]
            [Validation(Required=false)]
            public string FromStaffId { get; set; }

            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("toStaffId")]
            [Validation(Required=false)]
            public string ToStaffId { get; set; }

            [NameInMap("vOrgs")]
            [Validation(Required=false)]
            public List<BatchAddActingManagerRelationsRequestItemsVOrgs> VOrgs { get; set; }
            public class BatchAddActingManagerRelationsRequestItemsVOrgs : TeaModel {
                [NameInMap("fullChain")]
                [Validation(Required=false)]
                public bool? FullChain { get; set; }

                [NameInMap("fullDeptName")]
                [Validation(Required=false)]
                public string FullDeptName { get; set; }

                [NameInMap("managerStaffIds")]
                [Validation(Required=false)]
                public List<string> ManagerStaffIds { get; set; }

                /// <summary>
                /// <para>This parameter is required.</para>
                /// </summary>
                [NameInMap("vOrgNo")]
                [Validation(Required=false)]
                public string VOrgNo { get; set; }

                [NameInMap("visibleConfig")]
                [Validation(Required=false)]
                public BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig VisibleConfig { get; set; }
                public class BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig : TeaModel {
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

    }

}
