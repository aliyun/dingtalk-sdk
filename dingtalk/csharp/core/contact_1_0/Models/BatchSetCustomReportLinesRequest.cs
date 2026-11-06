// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class BatchSetCustomReportLinesRequest : TeaModel {
        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("items")]
        [Validation(Required=false)]
        public List<BatchSetCustomReportLinesRequestItems> Items { get; set; }
        public class BatchSetCustomReportLinesRequestItems : TeaModel {
            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("managerStaffId")]
            [Validation(Required=false)]
            public string ManagerStaffId { get; set; }

            [NameInMap("managerStaffIds")]
            [Validation(Required=false)]
            public List<string> ManagerStaffIds { get; set; }

            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("staffId")]
            [Validation(Required=false)]
            public string StaffId { get; set; }

        }

    }

}
