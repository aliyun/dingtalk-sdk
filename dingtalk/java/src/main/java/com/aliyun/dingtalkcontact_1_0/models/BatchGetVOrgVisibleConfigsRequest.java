// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetVOrgVisibleConfigsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("staffIds")
    public java.util.List<String> staffIds;

    public static BatchGetVOrgVisibleConfigsRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchGetVOrgVisibleConfigsRequest self = new BatchGetVOrgVisibleConfigsRequest();
        return TeaModel.build(map, self);
    }

    public BatchGetVOrgVisibleConfigsRequest setStaffIds(java.util.List<String> staffIds) {
        this.staffIds = staffIds;
        return this;
    }
    public java.util.List<String> getStaffIds() {
        return this.staffIds;
    }

}
