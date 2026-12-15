// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class PageKanjianRecordAnalysisRequest extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>cGc6bzE</p>
     */
    @NameInMap("cursor")
    public String cursor;

    /**
     * <strong>example:</strong>
     * <p>1</p>
     */
    @NameInMap("pageSize")
    public Long pageSize;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>record0001</p>
     */
    @NameInMap("recordId")
    public String recordId;

    public static PageKanjianRecordAnalysisRequest build(java.util.Map<String, ?> map) throws Exception {
        PageKanjianRecordAnalysisRequest self = new PageKanjianRecordAnalysisRequest();
        return TeaModel.build(map, self);
    }

    public PageKanjianRecordAnalysisRequest setCursor(String cursor) {
        this.cursor = cursor;
        return this;
    }
    public String getCursor() {
        return this.cursor;
    }

    public PageKanjianRecordAnalysisRequest setPageSize(Long pageSize) {
        this.pageSize = pageSize;
        return this;
    }
    public Long getPageSize() {
        return this.pageSize;
    }

    public PageKanjianRecordAnalysisRequest setRecordId(String recordId) {
        this.recordId = recordId;
        return this;
    }
    public String getRecordId() {
        return this.recordId;
    }

}
