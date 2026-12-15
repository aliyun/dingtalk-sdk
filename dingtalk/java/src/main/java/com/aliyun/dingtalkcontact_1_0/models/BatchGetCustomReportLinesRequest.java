// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetCustomReportLinesRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("staffIds")
    public java.util.List<String> staffIds;

    public static BatchGetCustomReportLinesRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchGetCustomReportLinesRequest self = new BatchGetCustomReportLinesRequest();
        return TeaModel.build(map, self);
    }

    public BatchGetCustomReportLinesRequest setStaffIds(java.util.List<String> staffIds) {
        this.staffIds = staffIds;
        return this;
    }
    public java.util.List<String> getStaffIds() {
        return this.staffIds;
    }

}
