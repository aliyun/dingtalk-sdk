// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class ListMinutesCollaboratorsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>lJcRnm39OsU4jlFVmRGXXXXX</p>
     */
    @NameInMap("unionId")
    public String unionId;

    public static ListMinutesCollaboratorsRequest build(java.util.Map<String, ?> map) throws Exception {
        ListMinutesCollaboratorsRequest self = new ListMinutesCollaboratorsRequest();
        return TeaModel.build(map, self);
    }

    public ListMinutesCollaboratorsRequest setUnionId(String unionId) {
        this.unionId = unionId;
        return this;
    }
    public String getUnionId() {
        return this.unionId;
    }

}
