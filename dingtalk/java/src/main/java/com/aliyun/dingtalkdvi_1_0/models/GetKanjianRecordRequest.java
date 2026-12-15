// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianRecordRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>record0001</p>
     */
    @NameInMap("recordId")
    public String recordId;

    public static GetKanjianRecordRequest build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianRecordRequest self = new GetKanjianRecordRequest();
        return TeaModel.build(map, self);
    }

    public GetKanjianRecordRequest setRecordId(String recordId) {
        this.recordId = recordId;
        return this;
    }
    public String getRecordId() {
        return this.recordId;
    }

}
