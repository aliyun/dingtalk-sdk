<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vstorage_2_0\Models;

use AlibabaCloud\Tea\Model;

class ListRecentsShrinkRequest extends Model
{
    /**
     * @var string
     */
    public $fileTypesShrink;

    /**
     * @var int
     */
    public $maxResults;

    /**
     * @var string
     */
    public $nextToken;

    /**
     * @var string
     */
    public $operateTypesShrink;

    /**
     * @var string
     */
    public $operatorId;
    protected $_name = [
        'fileTypesShrink' => 'fileTypes',
        'maxResults' => 'maxResults',
        'nextToken' => 'nextToken',
        'operateTypesShrink' => 'operateTypes',
        'operatorId' => 'operatorId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->fileTypesShrink) {
            $res['fileTypes'] = $this->fileTypesShrink;
        }
        if (null !== $this->maxResults) {
            $res['maxResults'] = $this->maxResults;
        }
        if (null !== $this->nextToken) {
            $res['nextToken'] = $this->nextToken;
        }
        if (null !== $this->operateTypesShrink) {
            $res['operateTypes'] = $this->operateTypesShrink;
        }
        if (null !== $this->operatorId) {
            $res['operatorId'] = $this->operatorId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return ListRecentsShrinkRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['fileTypes'])) {
            $model->fileTypesShrink = $map['fileTypes'];
        }
        if (isset($map['maxResults'])) {
            $model->maxResults = $map['maxResults'];
        }
        if (isset($map['nextToken'])) {
            $model->nextToken = $map['nextToken'];
        }
        if (isset($map['operateTypes'])) {
            $model->operateTypesShrink = $map['operateTypes'];
        }
        if (isset($map['operatorId'])) {
            $model->operatorId = $map['operatorId'];
        }

        return $model;
    }
}
