// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class BatchSetVOrgVisibleConfigsRequest : TeaModel {
        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("items")]
        [Validation(Required=false)]
        public List<BatchSetVOrgVisibleConfigsRequestItems> Items { get; set; }
        public class BatchSetVOrgVisibleConfigsRequestItems : TeaModel {
            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("fromStaffId")]
            [Validation(Required=false)]
            public string FromStaffId { get; set; }

            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("staffId")]
            [Validation(Required=false)]
            public string StaffId { get; set; }

            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("vOrgNo")]
            [Validation(Required=false)]
            public string VOrgNo { get; set; }

            [NameInMap("visibleConfig")]
            [Validation(Required=false)]
            public BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig VisibleConfig { get; set; }
            public class BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig : TeaModel {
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
